-- Cadastro aberto: limite interno de 100 famílias, sem mostrar o número a ninguém fora do painel,
-- e registro da escola que indicou (link ?escola=...).
alter table public.perfis add column if not exists escola text;
alter table public.perfis drop constraint if exists perfis_escola_formato;
alter table public.perfis add constraint perfis_escola_formato check (escola is null or escola ~ '^[a-z0-9-]{2,40}$');

-- O público só sabe se o cadastro está aberto ou não.
create or replace function public.cadastro_aberto() returns boolean
language sql stable security definer set search_path to 'public' as $$
  select (select count(*) from public.perfis where papel = 'familia')
       < coalesce((select vagas_total from public.config where id = 1), 0);
$$;
revoke all on function public.cadastro_aberto() from public;
grant execute on function public.cadastro_aberto() to anon, authenticated, service_role;

-- O número de vagas fica só para o administrador.
create or replace function public.vagas_restantes() returns integer
language plpgsql stable security definer set search_path to 'public' as $$
begin
  if not public.is_admin() then raise exception 'sem_permissao'; end if;
  return greatest(0, (select vagas_total from public.config where id = 1)
    - (select count(*) from public.perfis where papel = 'familia'))::int;
end $$;
revoke all on function public.vagas_restantes() from public, anon;
grant execute on function public.vagas_restantes() to authenticated, service_role;

create or replace function public.novo_usuario() returns trigger
language plpgsql security definer set search_path to 'public' as $$
declare total int; usados int; tel text; esc text;
begin
  if lower(new.email) = 'rogerio@agenciazen.com.br' then
    insert into public.perfis(id, nome, email, papel, grupo, aceitou_termos_em)
    values (new.id, coalesce(new.raw_user_meta_data->>'nome','Rogerio'), new.email, 'admin', 'normal', now());
    return new;
  end if;
  select vagas_total into total from public.config where id = 1 for update;
  select count(*) into usados from public.perfis where papel = 'familia';
  if usados >= coalesce(total, 0) then
    raise exception 'sem_vagas';
  end if;
  tel := nullif(left(trim(coalesce(new.raw_user_meta_data->>'telefone','')), 40), '');
  esc := lower(trim(coalesce(new.raw_user_meta_data->>'escola','')));
  if esc !~ '^[a-z0-9-]{2,40}$' then esc := null; end if;
  insert into public.perfis(id, nome, email, telefone, grupo, aceitou_termos_em, escola)
  values (new.id, new.raw_user_meta_data->>'nome', new.email, tel, 'normal', now(), esc);
  return new;
end $$;

update public.config set vagas_total = 100, atualizado_em = now() where id = 1;
