create table if not exists public.users (
  id uuid primary key references auth.users(id) on delete cascade,
  email text,
  balance double precision not null default 0.5,
  game_state jsonb not null default '{}'::jsonb,
  last_active timestamptz default now()
);
