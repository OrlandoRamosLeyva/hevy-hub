ALTER TABLE public.workout_exercises
    DROP CONSTRAINT workout_exercises_index_key;

ALTER TABLE public.workout_exercises
    ADD CONSTRAINT workout_exercises_workout_index_key
    UNIQUE (workout_id, index);


ALTER TABLE public.workout_sets
    DROP CONSTRAINT workout_sets_index_key;

ALTER TABLE public.workout_sets
    ADD CONSTRAINT workout_sets_workout_exercise_index_key
    UNIQUE (workout_exercise_id, index);


ALTER TABLE public.routine_exercises
    DROP CONSTRAINT routine_exercises_index_key;

ALTER TABLE public.routine_exercises
    ADD CONSTRAINT routine_exercises_routine_index_key
    UNIQUE (routine_id, index);


ALTER TABLE public.routine_sets
    DROP CONSTRAINT routine_sets_index_key;

ALTER TABLE public.routine_sets
    ADD CONSTRAINT routine_sets_routine_exercise_index_key
    UNIQUE (routine_exercise_id, index);