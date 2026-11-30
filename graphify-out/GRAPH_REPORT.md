# Graph Report - ai_inventory_tool  (2026-11-30)

## Corpus Check
- 149 files · ~57,415 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 12 file(s) not represented in the graph (top: (none) 7, .example 1, .ini 1)

## Summary
- 1039 nodes · 2792 edges · 73 communities (43 shown, 30 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 177 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `07c72f59`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- a
- devDependencies
- react
- App Shell and Dashboard Layouts
- SmartInventory
- Public REST API Endpoints
- requirements.txt
- Database Migrations and Schema Fixes
- User Invitations System
- Item Management and Image Analysis
- cn
- LLM Service and Invoice Extraction
- dependencies
- get_analytics_overview
- workbox-f1770938.js
- Inventory Groups and Access Control
- package.json
- FastAPI Core and Rate Limiting
- AGENTS.md
- class-variance-authority
- API Key Authentication and Management
- Shadcn UI Component Configuration
- TypeScript Compiler Options
- r
- Model Context Protocol Server
- inventory.py
- Inventory Scope and Media Serving
- models.py
- Z
- Public Item and Gallery Access
- v
- PWA Web App Manifest
- db
- Public API Integration Tests
- frontend
- backend
- API Documentation UI Client
- s
- y
- WebSocket Connection Manager
- next-auth.d.ts
- Currency Conversion Service
- NextAuth Route Handler
- Next.js Build and PWA Config
- services
- SVG Documentation Icons
- os
- PostCSS Tailwind Configuration
- Application PWA Icons
- Framework and Platform Branding
- UUID TypeScript Declarations
- args
- depends_on
- healthcheck
- redis
- scripts
- frontend/README.md
- get_key_func
- @ducanh2912/next-pwa@^10.2.9
- @hookform/resolvers
- next-themes
- @radix-ui/react-dialog
- @radix-ui/react-label
- @radix-ui/react-separator
- @radix-ui/react-switch
- react-dom@19.2.3
- react-hook-form
- tailwind-merge
- RULES.md

## God Nodes (most connected - your core abstractions)
1. `User` - 84 edges
2. `cn()` - 57 edges
3. `Item` - 56 edges
4. `react` - 55 edges
5. `lucide-react` - 43 edges
6. `Button()` - 36 edges
7. `next-auth` - 35 edges
8. `InventoryGroup` - 31 edges
9. `API_BASE_URL` - 27 edges
10. `FolderDetailPage()` - 26 edges

## Surprising Connections (you probably didn't know these)
- `Backend Conventions (FastAPI, SQLModel)` --references--> `Session`  [INFERRED]
  AGENTS.md → frontend/types/next-auth.d.ts
- `Backend Conventions (FastAPI, SQLModel)` --references--> `validate_group_write_access()`  [INFERRED]
  AGENTS.md → backend/app/routers/inventory.py
- `Frontend Conventions (Next.js, TypeScript)` --references--> `useAuthFetcher()`  [INFERRED]
  AGENTS.md → frontend/hooks/useAuthFetcher.ts
- `Frontend Conventions (Next.js, TypeScript)` --references--> `cn()`  [INFERRED]
  AGENTS.md → frontend/lib/utils.ts
- `Backend Conventions (FastAPI, SQLModel)` --references--> `get_session()`  [INFERRED]
  AGENTS.md → backend/app/database.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Next.js Boilerplate Assets** — frontend_public_next_logo, frontend_public_vercel_logo, frontend_public_file_icon, frontend_public_globe_icon, frontend_public_window_icon [INFERRED 0.85]
- **Next.js Starter UI Icons** — frontend_public_file_icon, frontend_public_globe_icon, frontend_public_window_icon [INFERRED 0.85]

## Communities (73 total, 30 thin omitted)

### Community 1 - "devDependencies"
Cohesion: 0.09
Nodes (22): eslintConfig, devDependencies, eslint@^9, eslint-config-next@16.1.1, tailwindcss@^4, @tailwindcss/postcss@^4, tw-animate-css@^1.4.0, @types/node@^20 (+14 more)

### Community 2 - "react"
Cohesion: 0.05
Nodes (102): AdminPage(), dynamic, HomePage(), FolderDetailPage(), ItemDetailPage(), InventoryFoldersPage(), InvoicesPage(), DeveloperPage() (+94 more)

### Community 3 - "App Shell and Dashboard Layouts"
Cohesion: 0.13
Nodes (16): DashboardLayout(), metadata, RootLayout(), space, spaceGrotesk, viewport, ReconciliationModal(), AppSidebar() (+8 more)

### Community 4 - "SmartInventory"
Cohesion: 0.11
Nodes (18): 1. Configure Environment Variables, 1. Creating an Inventory, 2. Adding Items, 2. Build and Run, 3. Access the Application, 3. Analyzing Your Net Worth, 📂 Advanced Folder Management, 🧠 AI-Powered Automation (+10 more)

### Community 5 - "Public REST API Endpoints"
Cohesion: 0.15
Nodes (28): Item, bulk_create_items(), create_inventory(), create_item(), delete_inventory(), delete_item(), Envelope, ErrorResponse (+20 more)

### Community 6 - "requirements.txt"
Cohesion: 0.18
Nodes (10): alembic, fastapi, google-genai, mcp, openai, pydantic-settings, redis, slowapi (+2 more)

### Community 7 - "Database Migrations and Schema Fixes"
Cohesion: 0.11
Nodes (7): upgrade(), upgrade(), downgrade(), upgrade(), upgrade(), upgrade(), upgrade()

### Community 8 - "User Invitations System"
Cohesion: 0.06
Nodes (27): Invitation, create_invitation(), InvitationRequest, list_pending_invitations(), list_users(), resend_invitation(), revoke_invitation(), change_password() (+19 more)

### Community 9 - "Item Management and Image Analysis"
Cohesion: 0.07
Nodes (18): add_item_image(), analyze_item_manual(), create_item(), delete_item(), ensure_item_map_background(), generate_public_link(), get_item(), get_items() (+10 more)

### Community 10 - "cn"
Cohesion: 0.09
Nodes (43): ForceChangePasswordPage(), RegisterForm(), RegisterPage(), ProfilePage(), COLORS, InventoryFolderCard(), InventoryFolderCardProps, navItems (+35 more)

### Community 11 - "LLM Service and Invoice Extraction"
Cohesion: 0.12
Nodes (8): InvoiceItem, InvoiceMatchResponse, InvoiceSummary, ItemExtracted, LLMService, MatchingResult, MatchItem, UnmatchedItem

### Community 12 - "dependencies"
Cohesion: 0.11
Nodes (19): dependencies, framer-motion@^12.23.26, lucide-react@^0.562.0, next@16.1.1, next-auth@^4.24.5, @radix-ui/react-avatar@^1.1.11, @radix-ui/react-dropdown-menu@^2.1.16, @radix-ui/react-slot@^1.2.4 (+11 more)

### Community 14 - "workbox-f1770938.js"
Cohesion: 0.18
Nodes (10): b(), constructor(), deleteCacheAndMetadata(), F, get(), j(), k(), O() (+2 more)

### Community 15 - "Inventory Groups and Access Control"
Cohesion: 0.15
Nodes (18): InventoryGroup, InventoryGroupBase, SharedAccess, create_group(), get_group(), get_group_geojson(), GroupCreate, GroupUpdate (+10 more)

### Community 16 - "package.json"
Cohesion: 0.15
Nodes (12): clsx@^2.1.1, recharts@^3.6.0, zod@^4.2.1, name, overrides, glob, inflight, private (+4 more)

### Community 17 - "FastAPI Core and Rate Limiting"
Cohesion: 0.11
Nodes (6): Settings, init_db(), on_startup(), retry_stuck_items(), read_root(), analyze_item_background()

### Community 18 - "AGENTS.md"
Cohesion: 0.12
Nodes (14): Build, Lint, Test, Code Style and Design Guidelines, Commit Guidelines, Cursor/Copilot Rules, Docker Commands (CRITICAL), Feature Implementation Guidelines, File Hygiene, Frontend Conventions (Next.js, TypeScript) (+6 more)

### Community 20 - "API Key Authentication and Management"
Cohesion: 0.13
Nodes (12): get_user_from_api_key(), ApiKey, ApiKeyCreate, ApiKeyResponse, ApiKeySecret, create_key(), KeyRevokeResponse, list_keys() (+4 more)

### Community 21 - "Shadcn UI Component Configuration"
Cohesion: 0.11
Nodes (18): aliases, components, hooks, lib, ui, utils, iconLibrary, registries (+10 more)

### Community 22 - "TypeScript Compiler Options"
Cohesion: 0.11
Nodes (18): compilerOptions, allowJs, esModuleInterop, incremental, isolatedModules, jsx, lib, module (+10 more)

### Community 23 - "r"
Cohesion: 0.22
Nodes (6): et, h(), i, r, st(), U()

### Community 24 - "Model Context Protocol Server"
Cohesion: 0.19
Nodes (8): _execute_mcp_tool(), get_mcp_user(), _handle_jsonrpc_request(), handle_mcp_post(), handle_mcp_sse(), handle_mcp_sse_message(), mcp_info(), decode_access_token()

### Community 25 - "inventory.py"
Cohesion: 0.19
Nodes (8): Invoice, ItemUpdate, match_invoice(), websocket_endpoint_standard(), get_llm_service(), get_matching_service(), MatchingService, run_matching_background_task()

### Community 26 - "Inventory Scope and Media Serving"
Cohesion: 0.42
Nodes (11): User, download_item_image(), get_gallery_image_original(), get_gallery_image_thumbnail(), _get_gallery_images(), get_item_image(), get_item_original(), get_item_thumbnail() (+3 more)

### Community 27 - "models.py"
Cohesion: 0.17
Nodes (10): Backend Conventions (FastAPI, SQLModel), get_session(), get_current_user(), get_inventory_scope(), require_admin(), AIUsageLog, utc_now(), get_audit_logs() (+2 more)

### Community 28 - "Z"
Cohesion: 0.18
Nodes (3): G, V(), Z

### Community 29 - "Public Item and Gallery Access"
Cohesion: 0.30
Nodes (7): _get_public_gallery_filenames(), get_public_gallery_image(), get_public_gallery_thumbnail(), get_public_item(), _get_public_item(), get_public_item_image(), _transparent_pixel()

### Community 31 - "PWA Web App Manifest"
Cohesion: 0.20
Nodes (9): background_color, display, icons, name, orientation, scope, short_name, start_url (+1 more)

### Community 32 - "db"
Cohesion: 0.20
Nodes (10): container_name, environment, image, ports, restart, volumes, POSTGRES_DB, POSTGRES_PASSWORD (+2 more)

### Community 33 - "Public API Integration Tests"
Cohesion: 0.18
Nodes (4): test_openapi_schema_structure(), test_auth_failure(), test_inventory_and_item_crud_lifecycle(), test_shared_access_permissions()

### Community 34 - "frontend"
Cohesion: 0.25
Nodes (8): container_name, depends_on, env_file, environment, ports, stdin_open, tty, frontend

### Community 35 - "backend"
Cohesion: 0.29
Nodes (7): build, container_name, env_file, environment, ports, volumes, backend

### Community 36 - "API Documentation UI Client"
Cohesion: 0.48
Nodes (5): ApiDocsPage(), ApiDocsClient(), ApiDocsClientProps, CodeBlock(), MethodBadge()

### Community 37 - "s"
Cohesion: 0.33
Nodes (3): s, X(), z()

### Community 40 - "next-auth.d.ts"
Cohesion: 0.33
Nodes (5): next-auth, next-auth/jwt, JWT, Session, User

### Community 44 - "services"
Cohesion: 0.40
Nodes (4): services, volumes, app_media, postgres_data

### Community 45 - "SVG Documentation Icons"
Cohesion: 1.00
Nodes (3): File Document Icon, Globe Network Icon, Window UI Icon

### Community 52 - "args"
Cohesion: 0.40
Nodes (5): NEXT_PUBLIC_API_URL, NEXT_PUBLIC_APP_URL, args, context, build

### Community 53 - "depends_on"
Cohesion: 0.40
Nodes (5): depends_on, condition, db, redis, condition

### Community 56 - "healthcheck"
Cohesion: 0.40
Nodes (5): healthcheck, interval, retries, test, timeout

### Community 57 - "redis"
Cohesion: 0.40
Nodes (5): container_name, image, ports, restart, redis

### Community 58 - "scripts"
Cohesion: 0.40
Nodes (5): scripts, build, dev, lint, start

### Community 59 - "frontend/README.md"
Cohesion: 0.50
Nodes (3): Deploy on Vercel, Getting Started, Learn More

## Knowledge Gaps
- **14 isolated node(s):** `alembic`, `fastapi`, `google-genai`, `openai`, `pydantic-settings` (+9 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 337 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **30 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Backend Conventions (FastAPI, SQLModel)` connect `models.py` to `next-auth.d.ts`, `Item Management and Image Analysis`, `AGENTS.md`?**
  _High betweenness centrality (0.298) - this node is a cross-community bridge._
- **Are the 62 inferred relationships involving `User` (e.g. with `get_user_from_api_key()` and `get_current_user()`) actually correct?**
  _`User` has 62 INFERRED edges - model-reasoned connections that need verification._
- **What connects `alembic`, `fastapi`, `google-genai` to the rest of the system?**
  _14 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `devDependencies` be split into smaller, more focused modules?**
  _Cohesion score 0.09090909090909091 - nodes in this community are weakly interconnected._
- **Why does `next-auth` connect `react` to `App Shell and Dashboard Layouts`, `next-auth.d.ts`, `NextAuth Route Handler`, `cn`, `dependencies`, `package.json`?**
  _High betweenness centrality (0.183) - this node is a cross-community bridge._
- **Are the 36 inferred relationships involving `Item` (e.g. with `on_startup()` and `get_group_geojson()`) actually correct?**
  _`Item` has 36 INFERRED edges - model-reasoned connections that need verification._
- **Should `react` be split into smaller, more focused modules?**
  _Cohesion score 0.05421030582320905 - nodes in this community are weakly interconnected._