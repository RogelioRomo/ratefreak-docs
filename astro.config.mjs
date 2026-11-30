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
          { label: 'Choose your path', slug: 'getting-started' },
        ] },
        { label: 'Self-hosting', items: [
          { label: 'Installation & maintenance', slug: 'self-hosting/guide' },
          { label: 'Configuration & providers', slug: 'configuration' },
          { label: 'Provider responsibilities', slug: 'configuration/provider-responsibilities' },
        ] },
        { label: 'Operations', items: [{ autogenerate: { directory: 'operations' } }] },
        { label: 'Development', items: [{ autogenerate: { directory: 'development' } }] },
        { label: 'Architecture', collapsed: true, items: [{ autogenerate: { directory: 'architecture' } }] },
        { label: 'Releases', items: [{ autogenerate: { directory: 'releases' } }] },
        { label: 'About these docs', slug: 'about' },
      ],
    }),
  ],
});
