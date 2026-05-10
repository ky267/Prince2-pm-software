-- PRINCE2 Project Management System Database Schema

CREATE TABLE IF NOT EXISTS projects (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    project_name TEXT NOT NULL UNIQUE,
    description TEXT,
    start_date DATE NOT NULL,
    planned_end_date DATE NOT NULL,
    actual_end_date DATE,
    status TEXT DEFAULT 'Planning',
    budget_allocated DECIMAL(12, 2) NOT NULL,
    budget_spent DECIMAL(12, 2) DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS project_stages (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    project_id INTEGER NOT NULL,
    stage_name TEXT NOT NULL,
    stage_number INTEGER NOT NULL,
    planned_start DATE NOT NULL,
    planned_end DATE NOT NULL,
    actual_start DATE,
    actual_end DATE,
    status TEXT DEFAULT 'Not Started',
    progress_percentage INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS boq (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    project_id INTEGER NOT NULL,
    item_description TEXT NOT NULL,
    unit TEXT,
    quantity DECIMAL(10, 2),
    unit_price DECIMAL(12, 2),
    total_price DECIMAL(12, 2),
    category TEXT,
    notes TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS budget_tracking (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    project_id INTEGER NOT NULL,
    stage_id INTEGER,
    estimated_cost DECIMAL(12, 2),
    actual_cost DECIMAL(12, 2) DEFAULT 0,
    variance DECIMAL(12, 2),
    variance_reason TEXT,
    tracking_date DATE DEFAULT CURRENT_DATE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE,
    FOREIGN KEY (stage_id) REFERENCES project_stages(id) ON DELETE SET NULL
);

CREATE TABLE IF NOT EXISTS material_orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    project_id INTEGER NOT NULL,
    material_description TEXT NOT NULL,
    quantity DECIMAL(10, 2),
    unit_price DECIMAL(12, 2),
    total_cost DECIMAL(12, 2),
    order_date DATE NOT NULL,
    expected_delivery DATE,
    actual_delivery DATE,
    supplier_name TEXT,
    status TEXT DEFAULT 'Ordered',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS delay_tracking (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    project_id INTEGER NOT NULL,
    stage_id INTEGER,
    planned_date DATE NOT NULL,
    actual_date DATE NOT NULL,
    delay_days INTEGER,
    reason TEXT NOT NULL,
    impact_on_budget DECIMAL(12, 2),
    mitigation_plan TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE,
    FOREIGN KEY (stage_id) REFERENCES project_stages(id) ON DELETE SET NULL
);

CREATE TABLE IF NOT EXISTS meetings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    project_id INTEGER NOT NULL,
    meeting_title TEXT NOT NULL,
    meeting_date DATE NOT NULL,
    meeting_time TIME,
    duration_minutes INTEGER,
    attendees TEXT,
    audio_file_path TEXT,
    transcription TEXT,
    meeting_notes TEXT,
    action_items TEXT,
    ppt_generated INTEGER DEFAULT 0,
    ppt_file_path TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS whatsapp_messages (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    project_id INTEGER,
    sender_phone TEXT NOT NULL,
    message_text TEXT NOT NULL,
    message_type TEXT,
    ai_response TEXT,
    attachment_path TEXT,
    processed INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS ai_recommendations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    project_id INTEGER NOT NULL,
    recommendation_type TEXT,
    title TEXT NOT NULL,
    description TEXT,
    priority TEXT DEFAULT 'Medium',
    status TEXT DEFAULT 'Open',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (project_id) REFERENCES projects(id) ON DELETE CASCADE
);

CREATE INDEX idx_projects_status ON projects(status);
CREATE INDEX idx_stages_project ON project_stages(project_id);
CREATE INDEX idx_boq_project ON boq(project_id);
CREATE INDEX idx_budget_project ON budget_tracking(project_id);
CREATE INDEX idx_orders_project ON material_orders(project_id);
CREATE INDEX idx_meetings_project ON meetings(project_id);
CREATE INDEX idx_whatsapp_project ON whatsapp_messages(project_id);
