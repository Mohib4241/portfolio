export interface PhoneEntry {
  label: string;
  display: string;
  href: string;
}

export const profile = {
  firstName: "Mohibbul",
  lastName: "Bari",
  fullName: "Mohibbul Bari",
  email: "mohibbulbari64@gmail.com",
  // UAE number is primary.
  phones: [
    { label: "UAE", display: "+971 56 847 1683", href: "+971568471683" },
    { label: "India", display: "+91 82992 27068", href: "+918299227068" },
  ] satisfies PhoneEntry[],
  location: "Dubai, UAE",
  github: "https://github.com/Mohib4241",
  githubProjects: "https://github.com/Mohib4241",
  linkedin: "https://www.linkedin.com/in/mohibbul-bari-526725234/",
  leetcode: "https://leetcode.com/u/mohibbulbari64",
  snaptap: "https://snaptap.ae",
  // TODO(Mohibbul): replace public/mohibbul_resume.pdf with your latest CV
  // (the file name stays the same, so no code change is needed).
  resumeHref: "/mohibbul_resume.pdf",
  resumeFileName: "mohibbul_resume.pdf",
  // Phrases scrolling across the loading screen.
  loadingPhrases: ["A Technical Product Manager", "A Product Builder"],
  landingLead: "Technical",
  // Rotating title pairs: [top line, bottom line].
  landingTitles: [
    ["Product", "Manager"],
    ["Project", "Manager"],
    ["Product", "Builder"],
  ] satisfies [string, string][],
  about:
    "I'm an engineer who takes products from idea to live deployment. I co-founded SnapTap.ae, a home-maintenance platform, and Rebar, an AI app that reads structural drawings. As a Trainee Engineer at EFS Dubai, I built the Robonomics business case for director-level review and the IMS and QA audit platform, and I handle IWAATech, the workplace management application.",
  aboutExtra:
    "I combine requirements, costing and economic analysis with hands-on delivery across iOS, web, backend and cloud. Before this, I built fintech backends at Delta6Labs: idempotent payments, trading integrations and 100+ production issues resolved.",
};

export interface FocusArea {
  title: string;
  subtitle: string;
  description: string;
  tags: string[];
}

export const focusAreas: FocusArea[] = [
  {
    title: "PLAN",
    subtitle: "Product strategy and scoping",
    description:
      "Turn a customer or operational problem into a scoped roadmap with clear requirements, and keep stakeholders aligned from first idea to rollout.",
    tags: [
      "Product strategy",
      "Roadmapping",
      "Requirements",
      "Scoping",
      "Stakeholder communication",
      "Deployment planning",
    ],
  },
  {
    title: "ANALYSE",
    subtitle: "Costing and economic evaluation",
    description:
      "Build techno-economic models that decision makers can act on, with assumptions stated clearly and results tested under different scenarios.",
    tags: [
      "Costing",
      "Techno-economic models",
      "ROI",
      "NPV",
      "IRR",
      "Payback",
      "Scenario analysis",
      "Sensitivity analysis",
      "Management reporting",
    ],
  },
  {
    title: "DELIVER",
    subtitle: "End-to-end delivery",
    description:
      "Ship across iOS, web frontend, backend and cloud, with separate staging and production releases and CI/CD behind them.",
    tags: [
      "iOS",
      "Web frontend",
      "Backend",
      "Cloud",
      "Staging / Production",
      "CI/CD",
    ],
  },
];

export interface ProcessStep {
  step: string;
  title: string;
  description: string;
  example: string;
}

export const processSteps: ProcessStep[] = [
  {
    step: "01",
    title: "Discover",
    description:
      "Start with the problem, the people and the data before deciding what to build.",
    example:
      "At EFS, I collected cost and manpower data with operations teams, mapping 240+ contracted posts across 6 sites for the Robonomics case.",
  },
  {
    step: "02",
    title: "Scope",
    description:
      "Turn what I learned into requirements, priorities and a plan the team can act on.",
    example:
      "For Rebar, I define the product scope and features. For SnapTap, I positioned the platform around the customer's maintenance problem.",
  },
  {
    step: "03",
    title: "Build & Ship",
    description:
      "Deliver end to end and release in controlled stages, not all at once.",
    example:
      "SnapTap runs separate staging and production environments for controlled releases. At Delta6Labs, I implemented CI/CD pipelines.",
  },
  {
    step: "04",
    title: "Measure",
    description:
      "Judge the result with numbers, and keep watching it after launch.",
    example:
      "The Robonomics model tests ROI, NPV, IRR and payback with discount-rate sensitivity. In production, I used Sentry monitoring and resolved 100+ issues.",
  },
];

export interface CareerItem {
  role: string;
  company: string;
  year: string;
  description: string;
}

export const careerItems: CareerItem[] = [
  {
    role: "Trainee Engineer",
    company: "EFS Facilities Services, Dubai",
    year: "Sep 2026 — Present",
    description:
      "• Handle IWAATech, the in-house workplace management application: service management, subcontractor management and adoption across teams, and working on integrating IWAA (IWMS) with the CAFM system\n• Prepared the Robonomics business case for 10 Gausium Phantas robots across 6 sites, written for director-level review as the basis for a phased scale-up\n• Built the 5-year techno-economic model (CAPEX/OPEX, payback, ROI, NPV, IRR) and mapped 240+ manpower posts to a site-by-site robot allocation\n• Set break-even productivity targets and compared two commercial models: company-funded purchase and client-paid subscription\n• Built the internal Robonomics, IMS and QA platform to plan, record and track audits in one system",
  },
  {
    role: "Co-Founder",
    company: "SnapTap.ae",
    year: "2026 — Present",
    description:
      "• Co-founded a home-maintenance platform connecting clients with registered vendors across trades from electrical to home automation\n• Own the product end to end: iOS app, web frontend, backend and production deployment\n• Built vendor registration and onboarding, with separate staging and production environments for controlled releases\n• Lead product direction around the customer's maintenance problem and drive vendor acquisition",
  },
  {
    role: "Co-Founder",
    company: "Rebar (in development)",
    year: "2026 — Present",
    description:
      "• Co-founded an AI app for construction teams that reads structural drawings and site photos to interpret rebar details\n• Define product scope and features\n• Build the application and its AI drawing-reading workflow; an early version is live",
  },
  {
    role: "Associate Software Engineer",
    company: "Delta6Labs, Noida",
    year: "Jan 2026 — Apr 2026",
    description:
      "• Built fintech backend services for secure, high-concurrency transaction processing (Node.js, TypeScript, PostgreSQL, Redis)\n• Delivered idempotent payment workflows, MT5 trading integrations, WebAuthn authentication and Kafka event-driven services\n• Resolved 100+ production issues and shipped CI/CD pipelines and monitoring with Docker, AWS and Sentry",
  },
  {
    role: "Backend Developer Intern",
    company: "Delta6Labs, Noida",
    year: "Dec 2024 — Feb 2025",
    description:
      "• Developed REST APIs, RBAC modules and Redis caching\n• Improved backend performance and designed normalised PostgreSQL schemas",
  },
  {
    role: "Teaching Assistant (DSA & OOP)",
    company: "Coding Ninjas",
    year: "Jun 2024 — Dec 2024",
    description:
      "• Mentored 100+ students\n• Solved 1,000+ DSA and OOP doubts\n• Maintained a 4.58/5 student satisfaction rating",
  },
  {
    role: "Secretary",
    company: "IEEE Student Branch, AMU",
    year: "May 2024 — Jun 2026",
    description:
      "• Organised 50+ technical events, workshops and hackathons",
  },
  {
    role: "B.Tech — Electrical Engineering",
    company: "ZHCET, Aligarh Muslim University",
    year: "2022 — 2026",
    description:
      "• CGPA 7.985 / 10\n• Solved 700+ DSA problems across LeetCode, HackerRank and Coding Ninjas",
  },
  {
    role: "Diploma — Electrical Engineering",
    company: "University Polytechnic, AMU",
    year: "2019 — 2022",
    description:
      "• 89.58%\n• Gold Medalist: ranked 1st among 150+ Diploma Engineering students",
  },
];

export interface ProjectItem {
  title: string;
  category: string;
  problem: string;
  built: string;
  role: string;
  tools: string[];
  image: string;
  alt: string;
  link: string;
  linkLabel: string;
}

// Cover images are generated artwork (see design/project-covers/build.py).
// TODO(Mohibbul): swap any of them for a real screenshot by putting the file in
// public/images/ and changing the `image` path below.
export const projectItems: ProjectItem[] = [
  {
    title: "SnapTap.ae",
    category: "Co-founded product · Live",
    problem:
      "Clients need a reliable way to reach registered vendors for home maintenance.",
    built:
      "A platform linking clients with registered vendors across electrical, plumbing, HVAC, landscaping, joinery, cleaning, CCTV and home automation.",
    role: "Co-founder. I own the product from iOS app to deployment, set product direction and drive vendor acquisition.",
    tools: ["iOS", "Web", "Backend", "Staging / Production"],
    image: "/images/projects/snaptap.webp",
    alt: "Illustration of the SnapTap.ae app: a phone listing vendors, linked to trade icons",
    link: profile.snaptap,
    linkLabel: "Visit live",
  },
  {
    title: "Rebar AI",
    category: "Co-founded product · In development",
    problem:
      "Construction teams need to read reinforcement (rebar) details from structural drawings and site photos.",
    built:
      "An AI application that reads structural engineering drawings and site photos to interpret rebar details. An early version is live.",
    role: "Co-founder. I define the scope and features, and build the app and its AI drawing-reading workflow.",
    tools: ["AI workflow", "Web app"],
    image: "/images/projects/rebar-ai.webp",
    alt: "Illustration of an AI scanning a rebar cage drawing and marking detected bars",
    link: "https://d22gqdzv3q9j76.cloudfront.net",
    linkLabel: "Visit early version",
  },
  {
    title: "Robot Catalogue",
    category: "Interactive 3D robot teardown · Live",
    problem: "People need to see how each cleaning or inspection robot is built.",
    built:
      "An interactive 3D catalogue that opens robots up part by part, with X-ray shell, callouts, water-path view and hand-gesture control.",
    role: "Built it and deployed it live on Render.",
    tools: ["3D web app", "Hand gestures", "Render"],
    image: "/images/projects/robot-catalogue.webp",
    alt: "Illustration of a robot exploded into numbered parts",
    link: "https://m-3mdt.onrender.com",
    linkLabel: "Visit live",
  },
  {
    title: "3D Training Platform",
    category: "Soft & Hard Services · Live",
    problem:
      "Teach the operation and maintenance of soft and hard services machines.",
    built:
      "A 3D simulation of 9 machines with a four-step routine (Explore, Operate, Practise, Check), an English and Hinglish voice guide and safety-first isolation steps.",
    role: "Designed the learning routine and built the platform.",
    tools: ["3D simulation", "Voice guide", "Render"],
    image: "/images/projects/training-platform.webp",
    alt: "Illustration of a 3D motor next to the four learning steps",
    link: "https://efs-training.onrender.com",
    linkLabel: "Visit live",
  },
  {
    title: "ZentraX Exchange",
    category: "Cryptocurrency exchange · Live",
    problem:
      "A crypto exchange needs secure, production-grade wallet, deposit and withdrawal services.",
    built:
      "An exchange with wallet, deposits, withdrawals and secure transactions on scalable microservices with async processing, RBAC and OAuth2.",
    role: "Built the platform and designed its microservices, deployment and Sentry monitoring.",
    tools: ["Node.js", "PostgreSQL", "Redis", "Kafka", "RabbitMQ"],
    image: "/images/projects/zentrax.webp",
    alt: "Illustration of a candlestick chart, coin and order book",
    link: "https://zentrax-fe-core.onrender.com/",
    linkLabel: "Visit live",
  },
  {
    title: "Playto Pay",
    category: "Cross-border payouts · Live",
    problem:
      "Cross-border payouts need reliable, consistent financial operations.",
    built:
      "Payout infrastructure with ledger-based accounting, idempotent APIs, payout state machines, retries, background workers and AWS Lambda workflows.",
    role: "Developed the payout infrastructure and its reliability mechanisms.",
    tools: ["PostgreSQL", "Redis", "AWS Lambda"],
    image: "/images/projects/playto-pay.webp",
    alt: "Illustration of a globe with payment routes and a ledger",
    link: "https://playto-fe-core.onrender.com/",
    linkLabel: "Visit live",
  },
  {
    title: "High-Concurrency E-commerce Backend",
    category: "Backend project · GitHub",
    problem: "An order-processing backend has to stay correct under high concurrency.",
    built:
      "A scalable backend with JWT auth, RBAC, caching, rate limiting and ACID-compliant orders, Dockerised on AWS EC2 with automated CI/CD.",
    role: "Built the backend, its CI/CD pipeline and Sentry monitoring.",
    tools: ["Node.js", "PostgreSQL", "Redis", "JWT", "AWS EC2"],
    image: "/images/projects/ecommerce-backend.webp",
    alt: "Illustration of a cart sending requests through a rate limiter to servers, cache and database",
    link: "https://github.com/Mohib4241/Ecommerce",
    linkLabel: "View on GitHub",
  },
];

export interface TechGroup {
  title: string;
  items: string[];
}

export const techStack: TechGroup[] = [
  {
    title: "Product & PM tools",
    items: ["Jira", "Git", "Swagger", "Postman", "Sentry"],
  },
  {
    title: "Engineering",
    items: [
      "TypeScript",
      "JavaScript",
      "Node.js",
      "Express.js",
      "React",
      "Python",
      "PostgreSQL",
      "MongoDB",
      "Redis",
    ],
  },
  {
    title: "Cloud",
    items: ["AWS", "Docker", "GitHub Actions"],
  },
];

// Logos for the 3D tech-stack spheres. Only logos that already exist in
// public/images/ and match a skill in the CV are listed here.
// TODO(Mohibbul): add logos for Jira, Git, Postman, Python, PostgreSQL, Redis,
// AWS and Docker to public/images/ and list them here to show them in 3D.
export const techLogos: string[] = [
  "/images/react2.webp",
  "/images/node2.webp",
  "/images/express.webp",
  "/images/mongo.webp",
  "/images/typescript.webp",
  "/images/javascript.webp",
];
