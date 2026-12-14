(() => {
  const config = window.LARACHE_SUPABASE_CONFIG || {};
  const configured = /^https:\/\/[a-z0-9-]+\.supabase\.co$/i.test(config.url || "") &&
    typeof config.publishableKey === "string" && config.publishableKey.length > 20 &&
    !config.publishableKey.includes("YOUR_");
  const $ = (id) => document.getElementById(id);
  const setupNotice = $("setupNotice"), loginView = $("loginView"), dashboardView = $("dashboardView");
  let client = null, currentUser = null;

  if (!configured || !window.supabase?.createClient) {
    setupNotice.classList.remove("hidden");
    $("githubLogin").addEventListener("click", () => {
      $("loginMessage").textContent = "أكمل إعداد بيانات Supabase أولاً.";
    });
    $("emailLoginForm").addEventListener("submit", (event) => {
      event.preventDefault();
      $("loginMessage").textContent = "أكمل إعداد بيانات Supabase أولاً.";
    });
    return;
  }

  client = window.supabase.createClient(config.url, config.publishableKey, {
    auth: { persistSession: true, autoRefreshToken: true, detectSessionInUrl: true, flowType: "pkce" }
  });

  function showLogin(message = "", showSignOut = false) {
    currentUser = null;
    loginView.classList.remove("hidden");
    dashboardView.classList.add("hidden");
    $("signOut").classList.toggle("hidden", !showSignOut);
    $("loginMessage").textContent = message;
  }

  function showDashboard(user, role) {
    currentUser = user;
    loginView.classList.add("hidden");
    dashboardView.classList.remove("hidden");
    $("signOut").classList.remove("hidden");
    $("welcomeText").textContent = user.email || "تم تسجيل الدخول بنجاح";
    $("userRole").textContent = "الصلاحية: " + role;
    loadSiteStats();
  }

  async function recordActivity(action, detail = {}) {
    if (!currentUser) return;
    const { error } = await client.from("admin_activity").insert({
      user_id: currentUser.id, action, detail
    });
    if (error) console.warn("Activity logging:", error.message);
  }

  async function loadSiteStats() {
    const articleCount = $("articleCount");
    const sectionCount = $("sectionCount");
    const note = $("articleStatsNote");
    try {
      const response = await fetch("/admin/site-stats.json?ts=" + Date.now(), { cache: "no-store" });
      if (!response.ok) throw new Error("HTTP " + response.status);
      const stats = await response.json();
      if (!Number.isInteger(stats.articleCount) || !Number.isInteger(stats.sectionCount)) {
        throw new Error("Invalid stats payload");
      }
      articleCount.textContent = stats.articleCount.toLocaleString("ar-MA");
      sectionCount.textContent = stats.sectionCount.toLocaleString("ar-MA");
      note.textContent = "إحصاءات ملفات المحتوى المنشورة في آخر بناء";
    } catch (error) {
      articleCount.textContent = "—";
      sectionCount.textContent = "—";
      note.textContent = "تعذر تحميل إحصاءات البناء؛ أعد تحميل الصفحة لاحقاً.";
      console.warn("Larache site stats unavailable", error);
    }
  }

  async function loadActivity() {
    const list = $("activityList");
    list.innerHTML = '<p class="muted">جارٍ تحميل سجل النشاط…</p>';
    const { data, error } = await client.from("admin_activity")
      .select("action,detail,created_at").order("created_at", { ascending: false }).limit(8);
    if (error) {
      list.textContent = "تعذر تحميل سجل النشاط. تحقق من إعدادات RLS في Supabase.";
      return;
    }
    if (!data?.length) {
      list.innerHTML = '<p class="muted">لا توجد أنشطة مسجلة بعد. ستظهر هنا عمليات الدخول وفتح محرر المحتوى.</p>';
      return;
    }
    list.replaceChildren(...data.map((item) => {
      const row = document.createElement("div"); row.className = "activity-item";
      const label = document.createElement("span"); label.textContent = item.action;
      const time = document.createElement("time");
      time.dateTime = item.created_at;
      time.textContent = new Intl.DateTimeFormat("ar-MA", { dateStyle: "medium", timeStyle: "short" }).format(new Date(item.created_at));
      row.append(label, time); return row;
    }));
  }

  async function verifyMember(user, method) {
    const { data, error } = await client.from("admin_members")
      .select("role").eq("user_id", user.id).maybeSingle();
    if (error) {
      showLogin("تم تسجيل الدخول، لكن تعذر التحقق من صلاحيات الحساب بسبب مشكلة اتصال أو صلاحيات قاعدة البيانات. لم يتم حذف الجلسة؛ أعد المحاولة بعد قليل.", true);
      console.error("Larache membership verification failed", { code: error.code, message: error.message });
      return;
    }
    if (!data) {
      await client.auth.signOut();
      showLogin("هذا الحساب غير مضاف إلى قائمة مديري الموقع في Supabase.");
      return;
    }
    $("dbStatus").textContent = "متصل";
    $("dbSub").textContent = "تم التحقق من عضوية الحساب وصلاحياته";
    showDashboard(user, data.role);
    await recordActivity("تسجيل دخول عبر " + method + " إلى لوحة الإدارة");
    await loadActivity();
  }

  $("githubLogin").addEventListener("click", async (event) => {
    const button = event.currentTarget;
    button.disabled = true;
    button.textContent = "جارٍ تحويلك إلى GitHub…";
    $("loginMessage").textContent = "";
    try {
      const { error } = await client.auth.signInWithOAuth({
        provider: "github",
        options: {
          redirectTo: window.location.origin + "/admin",
          scopes: "read:user user:email"
        }
      });
      if (error) throw error;
    } catch (error) {
      button.disabled = false;
      button.innerHTML = '<span aria-hidden="true">GH</span> المتابعة باستخدام GitHub';
      $("loginMessage").textContent = "تعذر بدء تسجيل الدخول عبر GitHub. تحقق من اتصال الشبكة وإعداد مزود GitHub في Supabase ثم أعد المحاولة.";
      console.error("Larache GitHub OAuth start failed", { code: error?.code, message: error?.message });
    }
  });

  function explainEmailAuthError(error) {
    console.error("Larache email sign-in failed", {
      code: error?.code, status: error?.status, name: error?.name,
      message: error?.message, cause: error?.cause
    });
    const code = String(error?.code || "").toLowerCase();
    const message = String(error?.message || "");
    if (code === "invalid_credentials" || /invalid login credentials/i.test(message)) {
      return "البريد الإلكتروني أو كلمة المرور غير صحيحة.";
    }
    if (code === "email_not_confirmed" || /email not confirmed/i.test(message)) {
      return "هذا البريد غير مؤكّد في Supabase Auth. أكّد البريد أولاً ثم أعد المحاولة.";
    }
    if (/email logins are disabled|email provider is disabled|email sign.?in.*disabled/i.test(message)) {
      return "تسجيل الدخول بالبريد معطّل في إعدادات Supabase. فعّل Email provider من Authentication → Sign In / Providers.";
    }
    if (code === "too_many_requests" || /rate limit|too many requests/i.test(message)) {
      return "تجاوزت محاولات تسجيل الدخول المسموح بها مؤقتاً. انتظر قليلاً ثم أعد المحاولة.";
    }
    if (/failed to fetch|networkerror|load failed|network request failed/i.test(message) || error?.name === "AuthRetryableFetchError") {
      return "تعذر إكمال اتصال المتصفح بخدمة المصادقة. جارٍ فحص نقطة اتصال Supabase…";
    }
    const diagnostic = code || (error?.status ? "HTTP " + error.status : "AUTH_ERROR");
    return "رفض Supabase تسجيل الدخول (" + diagnostic + "). افتح Console في المتصفح لمعرفة تفاصيل الخطأ.";
  }

  async function diagnoseAuthTransport(error) {
    const details = {
      name: error?.name || "UnknownError",
      code: error?.code || null,
      status: Number.isFinite(error?.status) ? error.status : null,
      message: String(error?.message || "No error message")
    };
    const isTransportFailure = details.name === "AuthRetryableFetchError" ||
      details.status === 0 ||
      /failed to fetch|networkerror|load failed|network request failed|fetch failed/i.test(details.message);

    if (!isTransportFailure && details.status && details.status >= 500) {
      console.error("Supabase Auth server returned an error", details);
      return "خدمة Supabase Auth ردّت بخطأ HTTP " + details.status + ". المشكلة من خدمة المصادقة أو إعدادها، وليست من كلمة المرور. راجع سجلات Auth وإعداد Authentication → Sessions.";
    }

    try {
      const response = await fetch(config.url + "/auth/v1/health", {
        method: "GET",
        headers: { apikey: config.publishableKey },
        cache: "no-store"
      });
      console.info("Supabase Auth health probe", {
        status: response.status,
        ok: response.ok,
        authError: details
      });

      if (response.ok) {
        return "خدمة Supabase تستجيب (HTTP " + response.status + ")، لكن طلب تسجيل الدخول لم يكتمل. الاحتمال الأقرب أن المتصفح أو الشبكة يحظر طلب POST/فحص CORS إلى /auth/v1/token. جرّب نافذة خاصة أو متصفحاً آخر، وأوقف VPN ومانع الإعلانات مؤقتاً. إذا استمرت المشكلة، افحص طلب token في تبويب Network.";
      }
      if (response.status >= 500) {
        return "نقطة اتصال Supabase Auth أعادت HTTP " + response.status + ". هذا خلل في خدمة المصادقة أو إعداد Sessions؛ تحقق من سجلات Auth في Supabase.";
      }
      return "تعذر فحص خدمة Supabase Auth (HTTP " + response.status + "). تحقق من مفتاح Publishable واتصال الشبكة، ثم أعد المحاولة.";
    } catch (probeError) {
      console.error("Supabase Auth health probe failed", {
        name: probeError?.name,
        message: probeError?.message,
        authError: details
      });
      return "المتصفح لا يستطيع الوصول إلى Supabase Auth. لم يصل طلب تسجيل الدخول إلى الخادم على الأرجح. جرّب تعطيل VPN/مانع الإعلانات أو التبديل بين Wi-Fi وبيانات الهاتف، ثم أعد المحاولة.";
    }
  }

  $("emailLoginForm").addEventListener("submit", async (event) => {
    event.preventDefault();
    const button = $("emailLogin");
    const email = $("email").value.trim();
    const password = $("password").value;
    if (!email || !password) {
      $("loginMessage").textContent = "أدخل البريد الإلكتروني وكلمة المرور.";
      return;
    }

    button.disabled = true;
    button.textContent = "جارٍ التحقق من بيانات الدخول…";
    $("loginMessage").textContent = "";
    try {
      const { data, error } = await client.auth.signInWithPassword({ email, password });
      if (error) {
        const transportFailure = error?.name === "AuthRetryableFetchError" ||
          error?.status === 0 ||
          /failed to fetch|networkerror|load failed|network request failed|fetch failed/i.test(String(error?.message || ""));
        $("loginMessage").textContent = transportFailure
          ? await diagnoseAuthTransport(error)
          : explainEmailAuthError(error);
        return;
      }
      if (!data?.user) {
        $("loginMessage").textContent = "لم يُرجع Supabase مستخدماً بعد تسجيل الدخول. أعد المحاولة.";
        return;
      }
      await verifyMember(data.user, "البريد الإلكتروني");
    } catch (error) {
      const transportFailure = error?.name === "AuthRetryableFetchError" ||
        error?.status === 0 ||
        /failed to fetch|networkerror|load failed|network request failed|fetch failed/i.test(String(error?.message || ""));
      $("loginMessage").textContent = transportFailure
        ? await diagnoseAuthTransport(error)
        : explainEmailAuthError(error);
    } finally {
      button.disabled = false;
      button.textContent = "تسجيل الدخول بالبريد الإلكتروني";
    }
  });

  $("signOut").addEventListener("click", async () => {
    await recordActivity("تسجيل الخروج من لوحة الإدارة");
    await client.auth.signOut();
    showLogin("تم تسجيل الخروج.");
  });

  $("refreshActivity").addEventListener("click", loadActivity);

  client.auth.getSession().then(({ data, error }) => {
    if (error) {
      showLogin("تعذر استعادة جلسة الدخول. حاول تسجيل الدخول مجدداً.", true);
      return;
    }
    if (data.session?.user) verifyMember(data.session.user, "جلسة محفوظة");
  }).catch((error) => {
    console.error("Larache session restore failed", { name: error?.name, message: error?.message });
    showLogin("تعذر الاتصال بخدمة المصادقة لاستعادة الجلسة. تحقق من الشبكة ثم أعد تحميل الصفحة.", true);
  });
  client.auth.onAuthStateChange((event, session) => {
    if (event === "SIGNED_OUT") showLogin();
    if (event === "TOKEN_REFRESHED" && session?.user) currentUser = session.user;
  });
})();
