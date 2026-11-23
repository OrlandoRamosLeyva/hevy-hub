CREATE TABLE routines (
    id UUID PRIMARY KEY, 
    title VARCHAR(255) NOT NULL,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE routine_exercises (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    routine_id UUID NOT NULL REFERENCES routines(id) ON DELETE CASCADE,
    "index" INTEGER NOT NULL,
    title VARCHAR(255),
    notes TEXT,
    exercise_template_id VARCHAR(50) REFERENCES exercise_templates(id) ON DELETE SET NULL,
    superset_id INTEGER
);

CREATE TABLE routine_sets (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    routine_exercise_id UUID NOT NULL REFERENCES routine_exercises(id) ON DELETE CASCADE,
    "index" INTEGER NOT NULL,
    type VARCHAR(50) DEFAULT 'normal',
    weight_kg NUMERIC(6,2),
    reps INTEGER,
    rep_range_start INTEGER,
    rep_range_end INTEGER,
    distance_meters NUMERIC(8,2),
    duration_seconds INTEGER,
    custom_metric NUMERIC(8,2)
);

CREATE INDEX idx_routine_exercises_routine_id ON routine_exercises(routine_id);
CREATE INDEX idx_routine_sets_exercise_id ON routine_sets(routine_exercise_id);