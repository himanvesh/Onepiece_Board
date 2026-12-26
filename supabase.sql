-- Run this once in Supabase: SQL Editor > New query > paste > Run.
create table listings (
  id bigint generated always as identity primary key,
  user_id uuid not null default auth.uid() references auth.users on delete cascade,
  card_id int not null, card_name text not null,
  price numeric(10,2) not null check (price >= 0),
  condition text not null default 'Near Mint',
  qty int not null default 1 check (qty > 0),
  contact text not null, note text default '',
  status text not null default 'active',
  created_at timestamptz not null default now()
);
create table wants (
  id bigint generated always as identity primary key,
  user_id uuid not null default auth.uid() references auth.users on delete cascade,
  card_id int not null, card_name text not null,
  max_price numeric(10,2) not null check (max_price >= 0),
  contact text not null, note text default '',
  status text not null default 'active',
  created_at timestamptz not null default now()
);
alter table listings enable row level security;
alter table wants enable row level security;
-- Signed-in members can read everything; people can only change their own rows.
create policy "read listings" on listings for select to authenticated using (true);
create policy "add listings" on listings for insert to authenticated with check (user_id = auth.uid());
create policy "edit listings" on listings for update to authenticated using (user_id = auth.uid());
create policy "delete listings" on listings for delete to authenticated using (user_id = auth.uid());
create policy "read wants" on wants for select to authenticated using (true);
create policy "add wants" on wants for insert to authenticated with check (user_id = auth.uid());
create policy "edit wants" on wants for update to authenticated using (user_id = auth.uid());
create policy "delete wants" on wants for delete to authenticated using (user_id = auth.uid());
