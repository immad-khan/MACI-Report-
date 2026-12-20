import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import PDFDocument from './diagram_renderer/node_modules/pdfkit/js/pdfkit.js';
import SVGtoPDF from './diagram_renderer/node_modules/svg-to-pdfkit/source.js';
import { Resvg } from './diagram_renderer/node_modules/@resvg/resvg-js/index.js';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const output = path.join(root, 'figures', 'chapter4');
const groups = [
  { output, files: [
    'software_architecture', 'system_sequence', 'verification_workflow',
    'persistence_model', 'postgres_schema', 'nosql_semistructured_model',
    ...['E1', 'E2', 'E3', 'E4', 'E5', 'E6', 'E7', 'E8'].flatMap(id => [`ssd_epic_${id}`, `workflow_epic_${id}`]),
  ] },
];
for (const group of groups) {
 for (const name of group.files) {
  const svgPath = path.join(group.output, `${name}.svg`);
  const svg = fs.readFileSync(svgPath, 'utf8');
  const dims = svg.match(/width="(\d+)" height="(\d+)"/);
  if (!dims) throw new Error(`Could not determine SVG dimensions: ${svgPath}`);
  const width = Number(dims[1]);
  const height = Number(dims[2]);

  const pdfPath = path.join(group.output, `${name}.pdf`);
  const doc = new PDFDocument({ size: [width, height], margin: 0, compress: true, autoFirstPage: false });
  doc.addPage({ size: [width, height], margin: 0 });
  SVGtoPDF(doc, svg, 0, 0, { width, height, preserveAspectRatio: 'xMidYMid meet' });
  doc.end();
  await new Promise((resolve, reject) => {
    const stream = fs.createWriteStream(pdfPath);
    doc.pipe(stream);
    stream.on('finish', resolve);
    stream.on('error', reject);
  });

  const pngPath = path.join(group.output, `${name}.png`);
  const png = new Resvg(svg, { fitTo: { mode: 'zoom', value: 3 } }).render().asPng();
  fs.writeFileSync(pngPath, png);
  console.log(`Rendered ${path.basename(pdfPath)} and ${path.basename(pngPath)}`);
 }
}
