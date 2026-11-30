# Graph Report - ai_inventory_tool  (2026-10-05)

## Corpus Check
- 28 files · ~69,708 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 962 nodes · 2452 edges · 56 communities (40 shown, 16 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 182 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Service Worker Caching
- Linting and Package Configuration
- Folder Details and API Key Management
- App Shell and Dashboard Layouts
- Admin and Inventory Folder Views
- Public REST API Endpoints
- Architecture and Design Conventions
- Database Migrations and Schema Fixes
- User Invitations System
- Item Management and Image Analysis
- Share Modals and User Navigation
- LLM Service and Invoice Extraction
- UI Libraries and Frontend Dependencies
- Database Session and Auth Dependencies
- User Registration and Profile
- Inventory Groups and Access Control
- Item Sharing and Public Views
- FastAPI Core and Rate Limiting
- Item Details and Gallery Management
- Login and Developer Scanner
- API Key Authentication and Management
- Shadcn UI Component Configuration
- TypeScript Compiler Options
- MCP Integration Tests
- Model Context Protocol Server
- Background Analysis Orchestration
- Inventory Scope and Media Serving
- Audit Logging and Usage Statistics
- App Shell Navigation and Inputs
- Public Item and Gallery Access
- Test Fixtures and User Setup
- PWA Web App Manifest
- MCP Stdio Bridge and DB Checker
- Public API Integration Tests
- Backend Configuration and Mailer
- Alembic Migrations Environment
- API Documentation UI Client
- Image Processing Service
- DuckDuckGo Price Estimation
- WebSocket Connection Manager
- NextAuth Types and Session Extensions
- Currency Conversion Service
- NextAuth Route Handler
- Next.js Build and PWA Config
- Startup Hooks and Recovery
- SVG Documentation Icons
- Backend Docker Entrypoint
- PostCSS Tailwind Configuration
- Application PWA Icons
- Framework and Platform Branding
- UUID TypeScript Declarations
- FastAPI Background Tasks
- Websocket Client Dependency

## God Nodes (most connected - your core abstractions)
1. `User` - 84 edges
2. `cn()` - 56 edges
3. `Item` - 56 edges
4. `react` - 54 edges
5. `lucide-react` - 42 edges
6. `next-auth` - 34 edges
7. `InventoryGroup` - 31 edges
8. `API_BASE_URL` - 27 edges
9. `sonner` - 25 edges
10. `SharedAccess` - 25 edges

## Surprising Connections (you probably didn't know these)
- `Project Rules and Governance` --semantically_similar_to--> `Docker Operational Instructions`  [INFERRED] [semantically similar]
  RULES.md → AGENTS.md
- `Specialized Inventory Modes` --semantically_similar_to--> `Specialized Inventories`  [INFERRED] [semantically similar]
  README.md → AGENTS.md
- `Service: backend` --conceptually_related_to--> `Backend Architectural Conventions`  [INFERRED]
  docker-compose.yml → AGENTS.md
- `check_item()` --uses--> `Item`  [INFERRED]
  backend/check_db.py → backend/app/models.py
- `google-genai` --implements--> `Dual AI Providers`  [INFERRED]
  backend/requirements.txt → README.md

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Task Lifecycle and Deployment Governance** — rules_project_rules, agent_workflows_finish_task_finish_task_workflow, agents_operational_instructions [INFERRED 0.85]
- **Next.js Boilerplate Assets** — frontend_public_next_logo, frontend_public_vercel_logo, frontend_public_file_icon, frontend_public_globe_icon, frontend_public_window_icon [INFERRED 0.85]
- **Next.js Starter UI Icons** — frontend_public_file_icon, frontend_public_globe_icon, frontend_public_window_icon [INFERRED 0.85]
- **Specialized Domain Inventories** — readme_specialized_modes, agents_specialized_inventories, readme_smartinventory [INFERRED 0.95]

## Communities (56 total, 16 thin omitted)

### Community 0 - "Service Worker Caching"
Cohesion: 0.06
Nodes (25): a, b(), constructor(), deleteCacheAndMetadata(), et, F, G, get() (+17 more)

### Community 1 - "Linting and Package Configuration"
Cohesion: 0.04
Nodes (45): eslintConfig, devDependencies, eslint, eslint-config-next, tailwindcss, @tailwindcss/postcss, tw-animate-css, @types/node (+37 more)

### Community 2 - "Folder Details and API Key Management"
Cohesion: 0.15
Nodes (28): FolderDetailPage(), Invitation, ApiKey, CameraCapture(), CameraCaptureProps, CreateUpdateFolderModal(), CreateUpdateFolderModalProps, ItemGalleryUploaderProps (+20 more)

### Community 3 - "App Shell and Dashboard Layouts"
Cohesion: 0.07
Nodes (27): frontend_app_globals, metadata, space, spaceGrotesk, viewport, QueueTab(), QueueTabProps, ReconciliationModal() (+19 more)

### Community 4 - "Admin and Inventory Folder Views"
Cohesion: 0.12
Nodes (23): dynamic, InventoryFoldersPage(), AnalyticsDashboard(), AuditLog(), PendingInvitationsTable(), AdminDashboard(), User, Group (+15 more)

### Community 5 - "Public REST API Endpoints"
Cohesion: 0.18
Nodes (37): bulk_create_items(), create_inventory(), create_item(), delete_inventory(), delete_item(), Envelope, ErrorResponse, get_inventory() (+29 more)

### Community 6 - "Architecture and Design Conventions"
Cohesion: 0.07
Nodes (30): Finish Task Workflow, Backend Architectural Conventions, Brutalism Design System, Frontend Architectural Conventions, Docker Operational Instructions, Specialized Inventories, alembic, fastapi (+22 more)

### Community 7 - "Database Migrations and Schema Fixes"
Cohesion: 0.08
Nodes (5): alembic, os, sqlalchemy, sqlalchemy_dialects, sqlmodel

### Community 8 - "User Invitations System"
Cohesion: 0.11
Nodes (33): Invitation, create_invitation(), InvitationRequest, BackgroundTasks, BaseModel, delete, limit, post (+25 more)

### Community 9 - "Item Management and Image Analysis"
Cohesion: 0.16
Nodes (34): Item, add_item_image(), analyze_item_manual(), create_item(), delete_item(), ensure_item_map_background(), generate_public_link(), get_item() (+26 more)

### Community 10 - "Share Modals and User Navigation"
Cohesion: 0.11
Nodes (25): Member, ShareManagerModal(), ShareManagerModalProps, Avatar(), AvatarFallback(), AvatarImage(), CardAction(), DialogOverlay() (+17 more)

### Community 11 - "LLM Service and Invoice Extraction"
Cohesion: 0.11
Nodes (18): InvoiceItem, InvoiceMatchResponse, InvoiceSummary, ItemExtracted, LLMService, MatchingResult, MatchItem, BaseModel (+10 more)

### Community 12 - "UI Libraries and Frontend Dependencies"
Cohesion: 0.07
Nodes (27): dependencies, class-variance-authority, clsx, @ducanh2912/next-pwa, framer-motion, @hookform/resolvers, lucide-react, next (+19 more)

### Community 13 - "Database Session and Auth Dependencies"
Cohesion: 0.16
Nodes (16): get_session(), get_current_user(), require_admin(), list_pending_invitations(), list_users(), get, get_analytics_overview(), get (+8 more)

### Community 14 - "User Registration and Profile"
Cohesion: 0.20
Nodes (11): COLORS, InventoryFolderCardProps, Card(), CardContent(), CardDescription(), CardFooter(), CardHeader(), CardTitle() (+3 more)

### Community 15 - "Inventory Groups and Access Control"
Cohesion: 0.20
Nodes (23): InventoryGroup, InventoryGroupBase, SQLModel, SharedAccess, create_group(), get_group(), get_group_geojson(), GroupCreate (+15 more)

### Community 16 - "Item Sharing and Public Views"
Cohesion: 0.11
Nodes (14): generateMetadata(), getItem(), Props, PublicSharePage(), InventoryAnalyticsTab(), InventoryAnalyticsTabProps, AnalyticsOverview, CategoryStat (+6 more)

### Community 17 - "FastAPI Core and Rate Limiting"
Cohesion: 0.10
Nodes (16): get_key_func(), Request, Strategy: - If user is authenticated (request.state.user), use user ID. -…, get, read_root(), MapboxService, Generates a static map image from Mapbox, saves it to /app/media/maps, and…, dotenv (+8 more)

### Community 18 - "Item Details and Gallery Management"
Cohesion: 0.14
Nodes (16): ItemDetailPage(), ItemGalleryUploader(), ItemPhotoUpdater(), ShareItemModal(), GalleryCarousel(), StaticMapThumbnail(), StaticMapThumbnailProps, Textarea() (+8 more)

### Community 19 - "Login and Developer Scanner"
Cohesion: 0.11
Nodes (11): TODO: Get auth token if needed, or rely on cookie/session if configured, ApiKeyManager(), Badge(), badgeVariants, BrutalistSelect, BrutalistSelectProps, GeolocationState, Location (+3 more)

### Community 20 - "API Key Authentication and Management"
Cohesion: 0.18
Nodes (17): get_user_from_api_key(), Session, ApiKey, ApiKeyCreate, ApiKeyResponse, ApiKeySecret, create_key(), KeyRevokeResponse (+9 more)

### Community 21 - "Shadcn UI Component Configuration"
Cohesion: 0.11
Nodes (18): aliases, components, hooks, lib, ui, utils, iconLibrary, registries (+10 more)

### Community 22 - "TypeScript Compiler Options"
Cohesion: 0.11
Nodes (18): compilerOptions, allowJs, esModuleInterop, incremental, isolatedModules, jsx, lib, module (+10 more)

### Community 23 - "MCP Integration Tests"
Cohesion: 0.16
Nodes (13): TestClient, MCP endpoint must support Bearer JWT authentication., Test initialize and tools/list JSON-RPC calls over HTTP POST., Test executing tools via tools/call and verify per-user isolation., MCP endpoints must require valid authentication., test_mcp_auth_required(), test_mcp_jwt_auth(), test_mcp_protocol_handshake_and_tools_list() (+5 more)

### Community 24 - "Model Context Protocol Server"
Cohesion: 0.20
Nodes (14): Any, _execute_mcp_tool(), get_mcp_user(), _handle_jsonrpc_request(), handle_mcp_post(), handle_mcp_sse(), handle_mcp_sse_message(), mcp_info() (+6 more)

### Community 25 - "Background Analysis Orchestration"
Cohesion: 0.17
Nodes (10): asyncio, analyze_item_background(), Background task to analyze an item image using LLM. Handles rate limits and…, AnalyticsService, Aggregates user inventory data and normalizes to USD., get_llm_service(), run_matching_background_task(), httpx (+2 more)

### Community 26 - "Inventory Scope and Media Serving"
Cohesion: 0.32
Nodes (14): get_inventory_scope(), Returns a list of InventoryGroup IDs that the user has access to. This…, User, download_item_image(), get_gallery_image_original(), get_gallery_image_thumbnail(), _get_gallery_images(), get_item_image() (+6 more)

### Community 27 - "Audit Logging and Usage Statistics"
Cohesion: 0.29
Nodes (8): AIUsageLog, utc_now(), get_audit_logs(), get_usage_stats(), get, Session, MonitoringService, datetime

### Community 28 - "App Shell Navigation and Inputs"
Cohesion: 0.23
Nodes (6): navItems, Checkbox, GalleryCarouselProps, SecureImage(), SecureImageProps, lucide-react

### Community 29 - "Public Item and Gallery Access"
Cohesion: 0.35
Nodes (10): _get_public_gallery_filenames(), get_public_gallery_image(), get_public_gallery_thumbnail(), _get_public_item(), get_public_item_image(), get, Get item details by public token. No auth required., Get item image by public token. No auth required. (+2 more)

### Community 30 - "Test Fixtures and User Setup"
Cohesion: 0.27
Nodes (8): client_fixture(), Session, Creates two distinct users (User A and User B) with their API keys., session_fixture(), test_data_fixture(), fixture, secrets, sqlmodel_pool

### Community 31 - "PWA Web App Manifest"
Cohesion: 0.20
Nodes (9): background_color, display, icons, name, orientation, scope, short_name, start_url (+1 more)

### Community 32 - "MCP Stdio Bridge and DB Checker"
Cohesion: 0.25
Nodes (6): check_item(), json, SmartInventory MCP Server - Stdio Bridge to Native HTTP MCP Server. This bridge…, sys, urllib_error, urllib_request

### Community 33 - "Public API Integration Tests"
Cohesion: 0.29
Nodes (8): Session, TestClient, Test that VIEWER role cannot write, while EDITOR role can write., Full lifecycle: create inventory -> create item -> bulk create -> update ->…, Requests without a valid API key must return 401., test_auth_failure(), test_inventory_and_item_crud_lifecycle(), test_shared_access_permissions()

### Community 34 - "Backend Configuration and Mailer"
Cohesion: 0.29
Nodes (5): Settings, BaseSettings, fastapi_mail, pathlib, pydantic_settings

### Community 35 - "Alembic Migrations Environment"
Cohesion: 0.29
Nodes (6): Invoice, Run migrations in 'offline' mode. This configures the context with just a URL…, Run migrations in 'online' mode. In this scenario we need to create an Engine…, run_migrations_offline(), run_migrations_online(), logging_config

### Community 37 - "Image Processing Service"
Cohesion: 0.33
Nodes (5): Saves original image and generates a thumbnail. Returns the filename (uuid +…, save_image(), io, pil, uuid

### Community 38 - "DuckDuckGo Price Estimation"
Cohesion: 0.33
Nodes (4): Searches for an approximate price for the given item query using DuckDuckGo.…, search_approximate_price(), duckduckgo_search, re

### Community 40 - "NextAuth Types and Session Extensions"
Cohesion: 0.33
Nodes (5): JWT, next-auth, next-auth/jwt, Session, User

### Community 45 - "SVG Documentation Icons"
Cohesion: 1.00
Nodes (3): File Document Icon, Globe Network Icon, Window UI Icon

## Knowledge Gaps
- **168 isolated node(s):** `Member`, `ShareManagerModalProps`, `CameraCaptureProps`, `Item`, `GeolocationState` (+163 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 343 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **16 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `User` connect `Inventory Scope and Media Serving` to `Alembic Migrations Environment`, `Public REST API Endpoints`, `User Invitations System`, `Item Management and Image Analysis`, `Startup Hooks and Recovery`, `Database Session and Auth Dependencies`, `Inventory Groups and Access Control`, `FastAPI Core and Rate Limiting`, `API Key Authentication and Management`, `Model Context Protocol Server`, `Background Analysis Orchestration`, `Audit Logging and Usage Statistics`, `Test Fixtures and User Setup`?**
  _High betweenness centrality (0.044) - this node is a cross-community bridge._
- **Why does `react` connect `Login and Developer Scanner` to `Linting and Package Configuration`, `Folder Details and API Key Management`, `App Shell and Dashboard Layouts`, `Admin and Inventory Folder Views`, `API Documentation UI Client`, `Share Modals and User Navigation`, `User Registration and Profile`, `Item Sharing and Public Views`, `Item Details and Gallery Management`, `App Shell Navigation and Inputs`?**
  _High betweenness centrality (0.024) - this node is a cross-community bridge._
- **Why does `Item` connect `Item Management and Image Analysis` to `MCP Stdio Bridge and DB Checker`, `Alembic Migrations Environment`, `Public REST API Endpoints`, `LLM Service and Invoice Extraction`, `Startup Hooks and Recovery`, `Database Session and Auth Dependencies`, `Inventory Groups and Access Control`, `FastAPI Core and Rate Limiting`, `Model Context Protocol Server`, `Background Analysis Orchestration`, `Inventory Scope and Media Serving`, `Audit Logging and Usage Statistics`, `Public Item and Gallery Access`, `Test Fixtures and User Setup`?**
  _High betweenness centrality (0.021) - this node is a cross-community bridge._
- **Are the 66 inferred relationships involving `User` (e.g. with `get_user_from_api_key()` and `get_current_user()`) actually correct?**
  _`User` has 66 INFERRED edges - model-reasoned connections that need verification._
- **Are the 39 inferred relationships involving `Item` (e.g. with `on_startup()` and `get_group_geojson()`) actually correct?**
  _`Item` has 39 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Member`, `ShareManagerModalProps`, `CameraCaptureProps` to the rest of the system?**
  _168 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Service Worker Caching` be split into smaller, more focused modules?**
  _Cohesion score 0.05541368743615935 - nodes in this community are weakly interconnected._