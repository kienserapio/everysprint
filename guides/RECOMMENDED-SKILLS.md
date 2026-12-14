# Recommended skills

EverySprint names third-party skills at each stage. They are **recommended, never required**: every stage and track file contains complete instructions on its own. When a recommended skill is installed, the agent loads it before working, without being asked. The exception is a skill marked "started by the user": the agent may suggest it, and never starts it.

Skills are maintained by their publishers. EverySprint does not bundle, copy, or vouch for them. Read a skill before installing it, as you would any code.

Publisher repositories were checked on 2026-12-03; emilkowalski/skills again on 2026-12-14.

## By stage

| Stage | Skills |
|---|---|
| 1 Discovery | `research`, `competitors`, `customer-research` |
| 2 Requirements Definition | `brainstorming`, `grilling`, `prototype` |
| 3 Architecture and Systems Engineering | `domain-modeling`, `codebase-design`, `to-spec`, and the best-practice skill for your database, payments, or monorepo tool |
| 4 Implementation Planning | `writing-plans`, `to-tickets`, `planning-with-files` |
| 5 Design Engineering | `ui-ux-pro-max`, `apple-design`, `animation-vocabulary`, `shadcn`; `learn-taste` (started by the user) |
| 6 Agentic Development | `subagent-driven-development`, `dispatching-parallel-agents`, `using-git-worktrees`, `test-driven-development`, `executing-plans`; for interfaces `shadcn`, `emil-design-eng`, `better-ui`, `apple-design`, `mobile-native`, `vercel-react-best-practices`, `vercel-react-native-skills` |
| 6 Refinement | `unslop-ui`, `find-animation-opportunities`, `improve-animations`, `break-ui`, `fix-layout-shift`, `interrupt-ui` |
| 7 Independent Verification and Validation | `verification-before-completion`, `code-review`, `systematic-debugging`, `web-design-guidelines`, `review-animations`, `audit-website`; `break-ui`, `fix-layout-shift`, `interrupt-ui` as report only |
| 8 Deployment Engineering and Operations | `deploy-to-vercel` (for that host), `expo-dev-client` (for mobile), `finishing-a-development-branch` |
| 9 Growth Engineering | `seo-audit`, `ai-seo`, `schema`, `site-architecture`, `programmatic-seo`, `aso`, `analytics`, `ab-testing`, `cro`, `signup`, `onboarding`, `launch`, `content-strategy`, `copywriting` |
| AI Engineering track | `prompt-engineering` |

## By publisher

| Publisher | Skills used by EverySprint |
|---|---|
| [mattpocock/skills](https://github.com/mattpocock/skills) | `research`, `grilling`, `prototype`, `domain-modeling`, `codebase-design`, `to-spec`, `to-tickets`, `tdd`, `code-review` |
| [obra/superpowers](https://github.com/obra/superpowers) | `brainstorming`, `writing-plans`, `executing-plans`, `subagent-driven-development`, `dispatching-parallel-agents`, `using-git-worktrees`, `test-driven-development`, `systematic-debugging`, `verification-before-completion`, `finishing-a-development-branch` |
| [OthmanAdi/planning-with-files](https://github.com/OthmanAdi/planning-with-files) | `planning-with-files` |
| [shadcn-ui/ui](https://github.com/shadcn-ui/ui) | `shadcn` |
| [jakubkrehel/skills](https://github.com/jakubkrehel/skills) | `better-ui` |
| [felipebasurto/unslop-ui](https://github.com/felipebasurto/unslop-ui) | `unslop-ui` |
| [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | `ui-ux-pro-max` |
| [emilkowalski/skills](https://github.com/emilkowalski/skills) | `emil-design-eng`, `apple-design`, `animation-vocabulary`, `find-animation-opportunities`, `improve-animations`, `review-animations`, `break-ui`, `fix-layout-shift`, `interrupt-ui`, `mobile-native`, `learn-taste` |
| [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | `web-design-guidelines`, `vercel-react-best-practices`, `vercel-react-native-skills`, `deploy-to-vercel` |
| [supabase/agent-skills](https://github.com/supabase/agent-skills) | `supabase-postgres-best-practices` |
| [neondatabase/agent-skills](https://github.com/neondatabase/agent-skills) | `neon-postgres` |
| [stripe/ai](https://github.com/stripe/ai) | `stripe-best-practices` |
| [vercel/turborepo](https://github.com/vercel/turborepo) | `turborepo` |
| [expo/skills](https://github.com/expo/skills) | `expo-dev-client` |
| [squirrelscan/skills](https://github.com/squirrelscan/skills) | `audit-website` |
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | `competitors`, `customer-research`, `seo-audit`, `ai-seo`, `schema`, `site-architecture`, `programmatic-seo`, `aso`, `analytics`, `ab-testing`, `cro`, `signup`, `onboarding`, `launch`, `content-strategy`, `copywriting` |
| [CodeAlive-AI/ai-driven-development](https://github.com/CodeAlive-AI/ai-driven-development) | `prompt-engineering` |

## Installing a skill

Most of these repositories can be installed with the open [skills CLI](https://github.com/vercel-labs/skills):

```bash
npx skills add <publisher>/<repository>
```

Some publishers ship their skills as a plugin for a specific tool. Follow each publisher's own instructions.

## Licensing note

Some skill repositories do not include a license. Without one, the code is not licensed for reuse or redistribution. Check before copying a skill into your own project.
