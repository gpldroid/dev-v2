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
    $("loginForm").addEventListener("submit", (event) => {
      event.preventDefault();
      $("loginMessage").textContent = "أكمل إعداد بيانات Supabase أولاً.";
    });
    return;
  }

  client = window.supabase.createClient(config.url, config.publishableKey, {
    auth: { persistSession: true, autoRefreshToken: true, detectSessionInUrl: true }
  });

  function showLogin(message = "") {
    currentUser = null;
    loginView.classList.remove("hidden");
    dashboardView.classList.add("hidden");
    $("signOut").classList.add("hidden");
    $("loginMessage").textContent = message;
  }

  function showDashboard(user, role) {
    currentUser = user;
    loginView.classList.add("hidden");
    dashboardView.classList.remove("hidden");
    $("signOut").classList.remove("hidden");
    $("welcomeText").textContent = user.email || "تم تسجيل الدخول بنجاح";
    $("userRole").textContent = "الصلاحية: " + role;
    loadActivity();
  }

  async function recordActivity(action, detail = {}) {
    if (!currentUser) return;
    const { error } = await client.from("admin_activity").insert({
      user_id: currentUser.id, action, detail
    });
    if (error) console.warn("Activity logging:", error.message);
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

  async function verifyMember(user) {
    const { data, error } = await client.from("admin_members")
      .select("role").eq("user_id", user.id).maybeSingle();
    if (error || !data) {
      await client.auth.signOut();
      showLogin("هذا الحساب غير مضاف إلى قائمة مديري الموقع.");
      return;
    }
    showDashboard(user, data.role);
    await recordActivity("تسجيل دخول إلى لوحة الإدارة");
  }

  $("loginForm").addEventListener("submit", async (event) => {
    event.preventDefault();
    const button = event.submitter;
    button.disabled = true; button.textContent = "جارٍ التحقق…";
    $("loginMessage").textContent = "";
    const email = $("email").value.trim(), password = $("password").value;
    const { data, error } = await client.auth.signInWithPassword({ email, password });
    button.disabled = false; button.innerHTML = 'دخول آمن <span>←</span>';
    if (error) { $("loginMessage").textContent = "تعذر تسجيل الدخول. تحقق من البريد وكلمة المرور."; return; }
    await verifyMember(data.user);
  });

  $("signOut").addEventListener("click", async () => {
    await recordActivity("تسجيل الخروج من لوحة الإدارة");
    await client.auth.signOut();
    showLogin("تم تسجيل الخروج.");
  });

  $("refreshActivity").addEventListener("click", loadActivity);

  document.querySelectorAll('.workspace-card[href="/admin/"]').forEach((link) => {
    link.addEventListener("click", () => recordActivity("فتح محرر محتوى Hugo"));
  });

  client.auth.getSession().then(({ data }) => {
    if (data.session?.user) verifyMember(data.session.user);
  });
  client.auth.onAuthStateChange((event, session) => {
    if (event === "SIGNED_OUT") showLogin();
    if (event === "TOKEN_REFRESHED" && session?.user) currentUser = session.user;
  });
})();
