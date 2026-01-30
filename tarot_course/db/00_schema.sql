-- Basic PostgreSQL schema for tarot course content
-- Assumes public schema; adjust if needed.

CREATE TABLE IF NOT EXISTS courses (
  id BIGSERIAL PRIMARY KEY,
  slug TEXT UNIQUE NOT NULL,
  title TEXT NOT NULL,
  description TEXT,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS stages (
  id BIGSERIAL PRIMARY KEY,
  course_id BIGINT NOT NULL REFERENCES courses(id) ON DELETE CASCADE,
  code TEXT NOT NULL,
  title TEXT NOT NULL,
  summary TEXT,
  sort_order INT NOT NULL,
  UNIQUE (course_id, code)
);

CREATE TABLE IF NOT EXISTS lessons (
  id BIGSERIAL PRIMARY KEY,
  stage_id BIGINT NOT NULL REFERENCES stages(id) ON DELETE CASCADE,
  code TEXT NOT NULL,
  title TEXT NOT NULL,
  objectives TEXT,
  outline TEXT,
  homework TEXT,
  lesson_type TEXT NOT NULL DEFAULT 'lesson',
  sort_order INT NOT NULL,
  UNIQUE (stage_id, code)
);

CREATE TABLE IF NOT EXISTS question_bank (
  id BIGSERIAL PRIMARY KEY,
  course_id BIGINT NOT NULL REFERENCES courses(id) ON DELETE CASCADE,
  stage_id BIGINT REFERENCES stages(id) ON DELETE SET NULL,
  lesson_id BIGINT REFERENCES lessons(id) ON DELETE SET NULL,
  code TEXT NOT NULL UNIQUE,
  qtype TEXT NOT NULL,
  difficulty TEXT,
  topic TEXT,
  stem TEXT NOT NULL,
  options JSONB,
  answer JSONB,
  analysis TEXT,
  rubric JSONB,
  created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS certificates (
  id BIGSERIAL PRIMARY KEY,
  course_id BIGINT NOT NULL REFERENCES courses(id) ON DELETE CASCADE,
  level TEXT NOT NULL,
  requirements JSONB,
  theory_weight INT NOT NULL,
  practical_weight INT NOT NULL,
  pass_total INT NOT NULL,
  pass_practical INT NOT NULL,
  UNIQUE (course_id, level)
);
