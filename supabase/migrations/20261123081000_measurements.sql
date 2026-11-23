-- Crear tabla de mediciones corporales
CREATE TABLE measurements (
    -- Usamos la fecha como Llave Primaria (Hevy usa la fecha como ID único)
    date DATE PRIMARY KEY, 
    weight_kg NUMERIC(5,2),
    lean_mass_kg NUMERIC(5,2),
    fat_percent NUMERIC(4,2),
    neck_cm NUMERIC(5,2),
    shoulder_cm NUMERIC(5,2),
    chest_cm NUMERIC(5,2),
    left_bicep_cm NUMERIC(5,2),
    right_bicep_cm NUMERIC(5,2),
    left_forearm_cm NUMERIC(5,2),
    right_forearm_cm NUMERIC(5,2),
    abdomen_cm NUMERIC(5,2),
    waist_cm NUMERIC(5,2),
    hips_cm NUMERIC(5,2),
    left_thigh_cm NUMERIC(5,2),
    right_thigh_cm NUMERIC(5,2),
    left_calf_cm NUMERIC(5,2),
    right_calf_cm NUMERIC(5,2),
    picture_url TEXT,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- Índice para búsquedas rápidas por fecha (opcional pero recomendado)
CREATE INDEX idx_measurements_date ON measurements(date);