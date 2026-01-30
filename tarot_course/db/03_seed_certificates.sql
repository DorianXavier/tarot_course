-- Seed certificate rules
INSERT INTO certificates (course_id, level, requirements, theory_weight, practical_weight, pass_total, pass_practical)
VALUES
  ((SELECT id FROM courses WHERE slug='tarot'), '初级', '{"stages":["L1","L2"],"notes":"完成L1-L2并通过理论考试"}'::jsonb, 40, 60, 60, 30),
  ((SELECT id FROM courses WHERE slug='tarot'), '中级', '{"stages":["L1","L2","L3","L4"],"notes":"完成L1-L4并提交2个案例作业"}'::jsonb, 40, 60, 70, 40),
  ((SELECT id FROM courses WHERE slug='tarot'), '高级', '{"stages":["L1","L2","L3","L4","L5"],"notes":"完成L1-L5并通过口试"}'::jsonb, 40, 60, 80, 50);
