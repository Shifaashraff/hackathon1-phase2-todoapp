---
name: database-skill
description: Design and manage databases including schema design, table creation, and migrations.
---

# Database Design & Management Skill

## Instructions

1. **Schema Design**
   - Identify entities and relationships
   - Normalize data where appropriate
   - Define primary and foreign keys
   - Choose correct data types

2. **Table Creation**
   - Create tables with constraints
   - Enforce uniqueness and indexes
   - Use defaults and nullable fields correctly
   - Maintain referential integrity

3. **Migrations**
   - Create versioned migrations
   - Apply and rollback schema changes
   - Keep migrations atomic and reversible
   - Sync schema across environments

4. **Data Integrity & Performance**
   - Add indexes for frequent queries
   - Use transactions for critical operations
   - Avoid over-indexing
   - Plan for scalability

## Best Practices
- Design schema before writing queries
- Use migrations instead of manual changes
- Name tables and columns consistently
- Avoid storing derived data unnecessarily
- Back up data before schema changes
- Test migrations in staging first