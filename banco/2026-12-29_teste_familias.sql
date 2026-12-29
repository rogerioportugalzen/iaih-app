-- Teste com famílias (v1). Só acrescenta: a versão beta-2026-12-29 continua funcionando com este banco.
alter table public.perfis
  add column if not exists origem text,
  add column if not exists conta_teste boolean not null default false,
  add column if not exists termos_versao text,
  add column if not exists termos_aceitos_em timestamptz;
alter table public.perfis drop constraint if exists perfis_origem_valida;
alter table public.perfis add constraint perfis_origem_valida
  check (origem is null or origem in ('conhecido','indicacao'));

create table if not exists public.eventos (
  id uuid primary key,
  user_id uuid not null default auth.uid() references auth.users(id) on delete cascade,
  crianca text check (crianca is null or crianca ~ '^k[0-9]{10,16}$'),
  passo text not null check (passo in ('crianca_cadastrada','pixel_pronto','abertura','conversa',
    'minijogo','missao_concluida','missao_repetida','oferta_vista','tenho_interesse','agora_nao',
    'opiniao_crianca','opiniao_responsavel')),
  valor text check (valor is null or valor ~ '^[a-z_]{1,30}$'),
  versao_app text not null check (versao_app ~ '^[a-z0-9.-]{1,30}$'),
  feito_em timestamptz not null,
  recebido_em timestamptz not null default now()
);
create index if not exists eventos_user_idx on public.eventos(user_id, crianca, passo);
create index if not exists eventos_data_idx on public.eventos(recebido_em);

alter table public.eventos enable row level security;
revoke all on public.eventos from public, anon, authenticated;
grant insert (id, user_id, crianca, passo, valor, versao_app, feito_em) on public.eventos to authenticated;
grant select on public.eventos to authenticated;

-- Só grava quem aceitou o texto novo de privacidade.
create or replace function public.aceitou_registro() returns boolean
language sql stable security definer set search_path to 'public' as $$
  select exists (select 1 from public.perfis where id = auth.uid() and termos_versao is not null);
$$;
revoke all on function public.aceitou_registro() from public, anon;
grant execute on function public.aceitou_registro() to authenticated;

drop policy if exists eventos_grava_proprios on public.eventos;
create policy eventos_grava_proprios on public.eventos for insert to authenticated
  with check (user_id = (select auth.uid()) and (select public.aceitou_registro()));
drop policy if exists eventos_admin_le on public.eventos;
create policy eventos_admin_le on public.eventos for select to authenticated
  using ((select public.is_admin()));

create or replace function public.aceitar_termos(p_versao text) returns void
language plpgsql security definer set search_path to 'public' as $$
begin
  if auth.uid() is null or p_versao !~ '^[0-9-]{10}$' then raise exception 'pedido_invalido'; end if;
  update public.perfis set termos_versao = p_versao, termos_aceitos_em = now() where id = auth.uid();
end $$;
revoke all on function public.aceitar_termos(text) from public, anon;
grant execute on function public.aceitar_termos(text) to authenticated;

create or replace function public.apagar_eventos_crianca(p_crianca text) returns void
language sql security definer set search_path to 'public' as $$
  delete from public.eventos where user_id = auth.uid() and crianca = p_crianca;
$$;
revoke all on function public.apagar_eventos_crianca(text) from public, anon;
grant execute on function public.apagar_eventos_crianca(text) to authenticated;

create or replace function public.marcar_conta_teste(p_conta uuid, p_teste boolean) returns void
language plpgsql security definer set search_path to 'public' as $$
begin
  if not public.is_admin() then raise exception 'sem_permissao'; end if;
  update public.perfis set conta_teste = coalesce(p_teste, false) where id = p_conta;
end $$;
revoke all on function public.marcar_conta_teste(uuid, boolean) from public, anon;
grant execute on function public.marcar_conta_teste(uuid, boolean) to authenticated;

create or replace function public.contas_confirmadas() returns table(user_id uuid, confirmado_em timestamptz)
language plpgsql stable security definer set search_path to 'public' as $$
begin
  if not public.is_admin() then raise exception 'sem_permissao'; end if;
  return query select u.id, u.email_confirmed_at from auth.users u where u.email_confirmed_at is not null;
end $$;
revoke all on function public.contas_confirmadas() from public, anon;
grant execute on function public.contas_confirmadas() to authenticated;

-- Guarda a origem do convite sem mexer na função atual de cadastro.
create or replace function public.perfil_origem() returns trigger
language plpgsql security definer set search_path to 'public' as $$
declare o text;
begin
  select lower(trim(coalesce(raw_user_meta_data->>'origem',''))) into o from auth.users where id = new.id;
  if o in ('conhecido','indicacao') then new.origem := o; end if;
  return new;
end $$;
revoke all on function public.perfil_origem() from public, anon, authenticated;
drop trigger if exists perfil_origem_antes on public.perfis;
create trigger perfil_origem_antes before insert on public.perfis
  for each row execute function public.perfil_origem();
