-- Reference schema. Apply it however you like: psql, a migration tool, or an
-- init script mounted into the database container.
create table if not exists rooms (
    id serial primary key,
    name text not null,
    capacity integer not null check (capacity > 0),
    price_per_night numeric(10, 2) not null check (price_per_night >= 0)
);

create table if not exists bookings (
    id serial primary key,
    room_id integer not null references rooms (id),
    guest_name text not null,
    check_in date not null,
    check_out date not null,
    created_at timestamptz not null default now(),
    check (check_out > check_in)
);

insert into rooms (name, capacity, price_per_night) values
    ('Single', 1, 79.00),
    ('Double', 2, 119.00),
    ('Suite', 4, 249.00)
on conflict do nothing;
