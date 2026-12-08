import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

export default defineConfig({
  site: process.env.SITE_URL || undefined,
  base: process.env.BASE_PATH || '/',
  trailingSlash: 'always',
  integrations: [
    starlight({
      title: 'RateFreak Docs',
      description: 'Install, operate and contribute to your self-hosted media community.',
      favicon: '/favicon.svg',
      customCss: ['./src/styles/custom.css'],
      social: [{ icon: 'github', label: 'RateFreak on GitHub', href: 'https://github.com/RogelioRomo/ratefreak' }],
      sidebar: [
        { label: 'Start here', items: [
          { label: 'Overview', slug: '' },
          { label: 'Install RateFreak', slug: 'self-hosting/guide' },
          { label: 'Maintenance', slug: 'self-hosting/maintenance' },
          { label: 'Configuration', slug: 'configuration' },
        ] },
        { label: 'Administration', items: [
          { label: 'Account data', slug: 'operations/account-data' },
          { label: 'Staff access', slug: 'operations/staff-access' },
          { label: 'Catalog & artwork', slug: 'operations/catalog-and-artwork' },
          { label: 'Provider requirements', slug: 'configuration/provider-responsibilities' },
          { label: 'Report a vulnerability', slug: 'operations/security' },
        ] },
        { label: 'Releases', items: [
          { label: 'v0.1.3 — current', slug: 'releases/0.1.3' },
          { label: 'Current status', slug: 'releases/project-status' },
          { label: 'Older releases', collapsed: true, items: [
            { label: 'v0.1.2', slug: 'releases/0.1.2' },
            { label: 'v0.1.1', slug: 'releases/0.1.1' },
            { label: 'v0.1.0', slug: 'releases/0.1.0' },
          ] },
        ] },
        { label: 'Development', collapsed: true, items: [
          { label: 'Contribute', slug: 'development/contributing' },
          { label: 'Local API setup', slug: 'development/api-and-setup' },
          { label: 'Web development', slug: 'development/web' },
          { label: 'PWA & mobile', slug: 'development/pwa' },
          { label: 'Prepare a release', slug: 'releases/preparing-a-release' },
        ] },
        { label: 'Technical reference', collapsed: true, items: [{ autogenerate: { directory: 'reference' } }] },
        { label: 'Architecture', collapsed: true, items: [{ autogenerate: { directory: 'architecture' } }] },
        { label: 'About these docs', slug: 'about' },
      ],
    }),
  ],
});
