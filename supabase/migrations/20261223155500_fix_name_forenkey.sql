ALTER TABLE public.exercise_templates
    RENAME COLUMN exercise_templates_id TO exercise_template_id;

ALTER TABLE public.routines
    RENAME COLUMN routines_id TO routine_id;

ALTER TABLE public.routine_exercises
    RENAME COLUMN routine_exercises_id TO routine_exercise_id;

ALTER TABLE public.routine_sets
    RENAME COLUMN routine_sets_id TO routine_set_id;

ALTER TABLE public.workouts
    RENAME COLUMN workouts_id TO workout_id;

ALTER TABLE public.workout_exercises
    RENAME COLUMN workout_exercises_id TO workout_exercise_id;

ALTER TABLE public.workout_sets
    RENAME COLUMN workout_sets_id TO workout_set_id;