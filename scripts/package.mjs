// Publish only the website, never development scripts, documentation or Git data.
import { mkdir, cp } from 'node:fs/promises';
const files = ['index.html','lp.html','robots.txt','sitemap.xml','assets','image/optimized','image/LOGO-1-300x209.png','image/LOGO-1-150x150.png','restauracao-de-fachadas','pintura-predial','manutencao-predial','impermeabilizacao','obras-corporativas','projetos','politica-de-privacidade'];
await mkdir('dist', {recursive:true});
for (const file of files) {
  const target = `dist/${file}`;
  await mkdir(target.substring(0,target.lastIndexOf('/')), {recursive:true});
  await cp(file,target,{recursive:true});
}
console.log('Static release prepared in dist/');
