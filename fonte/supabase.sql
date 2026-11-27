-- Petando! · táboa de resultados (proxecto Supabase "cousas", prefixo toca_)
create table if not exists public.toca_resultados (
  id bigint generated always as identity primary key,
  created_at timestamptz not null default now(),
  xogador text not null check (char_length(xogador) between 1 and 24),
  instrumento text not null default 'tpt' check (char_length(instrumento) <= 10),
  tipo text not null check (char_length(tipo) <= 10),
  xogo text not null check (char_length(xogo) <= 10),
  nivel smallint not null check (nivel between 0 and 9),
  puntos integer not null check (puntos between 0 and 200000),
  "precision" smallint check ("precision" between 0 and 100),
  detalle jsonb
);

create index if not exists toca_resultados_rank_idx
  on public.toca_resultados (xogo, nivel, tipo, puntos desc);

alter table public.toca_resultados enable row level security;

drop policy if exists "toca ler" on public.toca_resultados;
create policy "toca ler" on public.toca_resultados
  for select to anon, authenticated using (true);

drop policy if exists "toca gardar" on public.toca_resultados;
create policy "toca gardar" on public.toca_resultados
  for insert to anon, authenticated with check (true);
