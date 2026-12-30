CREATE TABLE public.hevy_connections (
    hevy_user_id UUID PRIMARY KEY,
    access_token TEXT NOT NULL,
    refresh_token TEXT NOT NULL,
    expires_at TIMESTAMPTZ NOT NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

ALTER TABLE public.hevy_connections
    ENABLE ROW LEVEL SECURITY;

REVOKE ALL ON TABLE public.hevy_connections
    FROM PUBLIC, anon, authenticated, service_role;