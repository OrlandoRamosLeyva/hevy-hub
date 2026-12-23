ALTER TABLE public.measurements
    DROP CONSTRAINT IF EXISTS measurements_pkey;

ALTER TABLE public.measurements
    DROP COLUMN IF EXISTS id;

ALTER TABLE public.measurements
    ADD CONSTRAINT measurements_pkey PRIMARY KEY (date);

ALTER TABLE public.measurements
    ALTER COLUMN created_at SET DEFAULT NOW();

DROP INDEX IF EXISTS public.idx_measurements_date;

