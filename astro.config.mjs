// @ts-check
import { defineConfig, fontProviders } from 'astro/config';

// https://astro.build/config
export default defineConfig({
  /* Necesario para las URLs canónicas y para las imágenes de
     previsualización: las redes sociales exigen rutas absolutas. */
  site: 'https://gabriela-marante.com',

  /* Al pasar el ratón por un enlace interno, la página siguiente se
     descarga por adelantado: al hacer clic ya está y el cambio es
     casi inmediato. */
  prefetch: {
    prefetchAll: true,
    defaultStrategy: 'hover',
  },

  /* Sharp de siempre, más WebP sin pérdida para quality={100}
     (ver src/lib/image-service.ts). */
  image: {
    service: { entrypoint: './src/lib/image-service.ts' },
  },

  fonts: [
    {
      provider: fontProviders.google(),
      name: 'Plus Jakarta Sans',
      cssVariable: '--font-plus-jakarta-sans',
      // Light (hero), Regular (footer y tags), Medium (nav y titular).
      // Sin esta lista Astro solo descargaría el peso 400.
      weights: [300, 400, 500],
      styles: ['normal'],
      subsets: ['latin'],
      display: 'swap',
    },
    {
      provider: fontProviders.google(),
      name: 'Epilogue',
      cssVariable: '--font-epilogue',
      // Medium (footer) y SemiBold (títulos de sección).
      weights: [500, 600],
      styles: ['normal'],
      subsets: ['latin'],
      display: 'swap',
    },
  ],
});
