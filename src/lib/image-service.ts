/* Servicio de imágenes: el de Astro (sharp) con un único añadido. Una
   imagen pedida como WebP con quality={100} se codifica en WebP sin
   pérdida: los mismos píxeles que el PNG original, pero en torno a la
   mitad de peso. Se usa en las capturas de interfaz de Continuum, donde
   el texto pequeño tiene que verse nítido. El resto de imágenes no
   cambia. */
import sharpService from 'astro/assets/services/sharp';
import type { LocalImageService } from 'astro';

const service: LocalImageService = {
  ...sharpService,
  transform(inputBuffer, transform, config, logger) {
    if (transform.format === 'webp' && Number(transform.quality) === 100) {
      const ajustes = config.service.config ?? {};
      return sharpService.transform(
        inputBuffer,
        { ...transform, quality: undefined },
        {
          ...config,
          service: {
            ...config.service,
            config: { ...ajustes, webp: { ...ajustes.webp, lossless: true } },
          },
        },
        logger,
      );
    }
    return sharpService.transform(inputBuffer, transform, config, logger);
  },
};

export default service;
