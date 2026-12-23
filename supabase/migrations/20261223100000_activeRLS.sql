ALTER TABLE public.measurements ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.exercise_templates ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.routines ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.routine_exercises ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.routine_sets ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.workouts ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.workout_exercises ENABLE ROW LEVEL SECURITY;
ALTER TABLE public.workout_sets ENABLE ROW LEVEL SECURITY;
REVOKE ALL PRIVILEGES ON TABLE
    public.measurements,
    public.exercise_templates,
    public.routines,
    public.routine_exercises,
    public.routine_sets,
    public.workouts,
    public.workout_exercises,
    public.workout_sets
FROM anon, authenticated;