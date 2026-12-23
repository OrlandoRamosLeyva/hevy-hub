ALTER TABLE public.exercise_templates
    RENAME COLUMN id TO exercise_templates_id;

ALTER TABLE public.routines
    RENAME COLUMN id TO routines_id;

ALTER TABLE public.routine_exercises
    RENAME COLUMN id TO routine_exercises_id;

ALTER TABLE public.routine_sets
    RENAME COLUMN id TO routine_sets_id;

ALTER TABLE public.workouts
    RENAME COLUMN id TO workouts_id;

ALTER TABLE public.workout_exercises
    RENAME COLUMN id TO workout_exercises_id;

ALTER TABLE public.workout_sets
    RENAME COLUMN id TO workout_sets_id;
