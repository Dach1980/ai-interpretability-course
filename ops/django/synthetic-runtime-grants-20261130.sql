-- Synthetic stage only. Run as postgres in dch_school with ON_ERROR_STOP.
BEGIN;
SET LOCAL lock_timeout = '5s';
DO $$
BEGIN
 IF current_database() <> 'dch_school' OR session_user <> 'postgres' THEN
  RAISE EXCEPTION 'WRONG_DATABASE_OR_ROLE';
 END IF;
 IF (SELECT count(*) FROM pg_tables WHERE schemaname='public') <> 12
 OR (SELECT count(*) FROM pg_sequences WHERE schemaname='public') <> 11
 OR (SELECT count(*) FROM public.django_migrations) <> 25
 OR EXISTS (SELECT 1 FROM public.auth_user)
 OR EXISTS (SELECT 1 FROM public.learner_progress) THEN
  RAISE EXCEPTION 'UNEXPECTED_SCHEMA_OR_DATA';
 END IF;
END $$;
REVOKE INSERT, UPDATE, DELETE ON
 public.auth_group, public.auth_group_permissions, public.auth_permission,
 public.auth_user_groups, public.auth_user_user_permissions,
 public.django_content_type, public.django_migrations FROM dch_app;
REVOKE ALL ON SEQUENCE
 public.auth_group_id_seq, public.auth_group_permissions_id_seq,
 public.auth_permission_id_seq, public.auth_user_groups_id_seq,
 public.auth_user_user_permissions_id_seq, public.django_content_type_id_seq,
 public.django_migrations_id_seq FROM dch_app;
ALTER DEFAULT PRIVILEGES FOR ROLE dch_owner IN SCHEMA public
 REVOKE INSERT, UPDATE, DELETE ON TABLES FROM dch_app;
ALTER DEFAULT PRIVILEGES FOR ROLE dch_owner IN SCHEMA public
 REVOKE USAGE ON SEQUENCES FROM dch_app;
DO $$
DECLARE
 t record;
 s record;
 writable boolean;
BEGIN
 FOR t IN SELECT tablename, tableowner FROM pg_tables WHERE schemaname='public' LOOP
  writable := t.tablename IN ('account_emailaddress','account_emailconfirmation','auth_user','django_session','learner_progress');
  IF t.tableowner <> 'dch_owner'
   OR NOT has_table_privilege('dch_app',format('public.%I',t.tablename),'SELECT')
   OR has_table_privilege('dch_app',format('public.%I',t.tablename),'INSERT') <> writable
   OR has_table_privilege('dch_app',format('public.%I',t.tablename),'UPDATE') <> writable
   OR has_table_privilege('dch_app',format('public.%I',t.tablename),'DELETE') <> writable
   OR has_table_privilege('dch_app',format('public.%I',t.tablename),'TRUNCATE')
   OR NOT has_table_privilege('dch_backup',format('public.%I',t.tablename),'SELECT')
   OR has_table_privilege('dch_backup',format('public.%I',t.tablename),'INSERT,UPDATE,DELETE,TRUNCATE')
  THEN RAISE EXCEPTION 'TABLE_PRIVILEGE_MISMATCH: %',t.tablename; END IF;
 END LOOP;
 FOR s IN SELECT sequencename, sequenceowner FROM pg_sequences WHERE schemaname='public' LOOP
  writable := s.sequencename IN ('account_emailaddress_id_seq','account_emailconfirmation_id_seq','auth_user_id_seq','learner_progress_id_seq');
  IF s.sequenceowner <> 'dch_owner'
   OR has_sequence_privilege('dch_app',format('public.%I',s.sequencename),'USAGE') <> writable
   OR has_sequence_privilege('dch_app',format('public.%I',s.sequencename),'UPDATE')
   OR NOT has_sequence_privilege('dch_backup',format('public.%I',s.sequencename),'SELECT')
   OR has_sequence_privilege('dch_backup',format('public.%I',s.sequencename),'USAGE,UPDATE')
  THEN RAISE EXCEPTION 'SEQUENCE_PRIVILEGE_MISMATCH: %',s.sequencename; END IF;
 END LOOP;
 IF has_schema_privilege('dch_app','public','CREATE') OR has_schema_privilege('dch_backup','public','CREATE')
 THEN RAISE EXCEPTION 'SCHEMA_CREATE_FORBIDDEN'; END IF;
END $$;
COMMIT;
SELECT 'DJANGO_PERMISSION_HARDENING=PASS' AS result;
