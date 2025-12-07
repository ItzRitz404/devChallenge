CREATE OR REPLACE FUNCTION tasks_ins(
    p_status TEXT,
    p_due_datetime TIMESTAMPTZ,
    p_title TEXT,
    p_id BIGINT,
    p_created_at TIMESTAMPTZ DEFAULT NULL,
    p_description TEXT DEFAULT NULL
)
RETURNS VOID 
LANGUAGE plpgsql
AS $$
BEGIN
    INSERT INTO tasks (
        status,
        description,
        due_datetime,
        title
    )
    VALUES (
        p_status,
        p_description,
        p_due_datetime,
        p_title
    );
END;
$$;

CREATE TABLE tasks (
    id           BIGSERIAL PRIMARY KEY,
    title        VARCHAR(255) NOT NULL,
    description  TEXT,
    status       VARCHAR(50) NOT NULL CHECK (status IN ('Pending', 'In Progress', 'Completed')),
    due_datetime TIMESTAMPTZ NOT NULL
);