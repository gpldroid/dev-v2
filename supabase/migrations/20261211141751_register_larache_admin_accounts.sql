-- Register the two explicitly approved Larache dashboard administrators.
-- This is idempotent and never grants access based on an email address.
-- The referenced accounts must already exist in auth.users.
insert into public.admin_members (user_id, role)
select u.id, 'admin'
from auth.users as u
where u.id in (
  'f75ce1fa-c409-42b6-ad4a-9e494ee82c32'::uuid,
  '51f1ab05-b090-43ff-ae47-24bc8fc58abc'::uuid
)
on conflict (user_id) do update
set role = excluded.role;
