CREATE TABLE workouts (
    id UUID PRIMARY KEY, 
    routine_id UUID REFERENCES routines(id) ON DELETE SET NULL, 
    title VARCHAR(255) NOT NULL,
    description TEXT,
    start_time TIMESTAMPTZ NOT NULL,
    end_time TIMESTAMPTZ,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE workout_exercises (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(), 
    workout_id UUID NOT NULL REFERENCES workouts(id) ON DELETE CASCADE,
    "index" INTEGER NOT NULL,
    title VARCHAR(255),
    notes TEXT,
    exercise_template_id VARCHAR(50) REFERENCES exercise_templates(id) ON DELETE SET NULL,
    superset_id INTEGER,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE workout_sets (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    workout_exercise_id UUID NOT NULL REFERENCES workout_exercises(id) ON DELETE CASCADE,
    "index" INTEGER NOT NULL,
    type VARCHAR(50) DEFAULT 'normal',
    weight_kg NUMERIC(6,2),
    reps INTEGER,
    distance_meters NUMERIC(8,2),
    duration_seconds INTEGER,
    rpe NUMERIC(3,1), 
    custom_metric NUMERIC(8,2),
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX idx_workouts_start_time ON workouts(start_time);
CREATE INDEX idx_workout_exercises_workout_id ON workout_exercises(workout_id);
CREATE INDEX idx_workout_sets_exercise_id ON workout_sets(workout_exercise_id);