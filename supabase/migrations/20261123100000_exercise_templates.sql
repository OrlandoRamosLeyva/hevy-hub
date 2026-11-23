
CREATE TABLE exercise_templates (
    id VARCHAR(50) PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    type VARCHAR(50),
    primary_muscle_group VARCHAR(100),
    -- En Postgres, TEXT[] crea un array de strings perfecto para listas
    secondary_muscle_groups TEXT[], 
    equipment VARCHAR(100),
    is_custom BOOLEAN DEFAULT FALSE,
    thumbnail_url TEXT,
    created_at TIMESTAMPTZ DEFAULT NOW()
);
CREATE INDEX idx_exercise_templates_title ON exercise_templates(title);