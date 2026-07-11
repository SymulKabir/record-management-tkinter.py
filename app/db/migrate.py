
def init_table(db_instance, db, table_name):
    db.execute(f"""
        CREATE TABLE IF NOT EXISTS `{table_name}` (
            id VARCHAR(36) PRIMARY KEY,
            name VARCHAR(255) NOT NULL,
            phone VARCHAR(30) NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    db_instance.commit()