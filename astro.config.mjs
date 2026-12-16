// @ts-check
import { defineConfig, fontProviders } from 'astro/config';

// https://astro.build/config
export default defineConfig({
  /* Necesario para las URLs canónicas y para las imágenes de
     previsualización: las redes sociales exigen rutas absolutas. */
  site: 'https://gabriela-marante.com',

  fonts: [
    {
      provider: fontProviders.google(),
      name: 'DM Mono',
      cssVariable: '--font-dm-mono',
      // Light, Regular y Medium: textos, navegación y etiquetas.
      weights: [300, 400, 500],
      styles: ['normal'],
      subsets: ['latin'],
      display: 'swap',
    },
    {
      provider: fontProviders.google(),
      name: 'Antonio',
      cssVariable: '--font-antonio',
      // Grotesca condensada para titulares.
      weights: [400, 500, 600],
      styles: ['normal'],
      subsets: ['latin'],
      display: 'swap',
    },
  ],
});
