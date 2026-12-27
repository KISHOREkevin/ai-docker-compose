╭──────────────────────────────────────────────────────╮
│          AI DOCKER COMPOSE GENERATOR                 │
│               PROJECT SCANNER                        │
╰──────────────────────────────────────────────────────╯

[INFO] Scanning project...
[INFO] Project path: /home/kishore/Projects/my-app

━━━ PROJECT OVERVIEW ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Project Name       : my-app
Project Type       : Backend Application
Primary Language   : JavaScript
Framework          : Express.js
Package Manager    : npm

━━━ DEPENDENCY ANALYSIS ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Runtime             : Node.js
Dependencies        : 8
Dev Dependencies    : 4

Detected Packages:
  • express
  • dotenv
  • cors
  • pg
  • sequelize
  • jsonwebtoken
  • bcrypt
  • helmet

━━━ DATABASE ANALYSIS ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Database            : PostgreSQL
ORM                 : Sequelize
Evidence            : package.json, src/config/database.js

━━━ PROJECT STRUCTURE ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Root Directory     : /home/kishore/Projects/my-app
Source Directory   : src/
Entry Point         : src/server.js

Configuration Files:
  ✓ package.json
  ✓ package-lock.json
  ✓ .env.example

Ignored Directories:
  • node_modules/
  • .git/
  • dist/

━━━ DOCKER READINESS ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Dockerfile          : Not found
Docker Compose      : Not found
Environment Sample  : Found

━━━ SCAN SUMMARY ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Files Discovered    : 24
Files Analyzed      : 12
Files Ignored       : 3
Warnings            : 0

[✓] Project scan completed successfully.

Next Step: Generate a structured project report for the AI agent.