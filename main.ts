import * as fs from 'node:fs';
import * as path from 'node:path';

function main() {
  try {
    const dir = import.meta.dirname ?? path.dirname(new URL(import.meta.url).pathname);
    const entryPath = path.join(dir, 'entry.png');

    if (!fs.existsSync(entryPath)) {
      console.error(`Error: entry file not found at ${entryPath}`);
      process.exit(1);
    }

    const buffer = fs.readFileSync(entryPath);
    const size = buffer.length;

    if (size < 1 || size > 1_048_576) {
      console.error(`Error: invalid file size ${size} bytes (must be 1..1,048,576 bytes)`);
      process.exit(1);
    }

    const isPng =
      buffer.length >= 8 &&
      buffer[0] === 0x89 &&
      buffer[1] === 0x50 &&
      buffer[2] === 0x4e &&
      buffer[3] === 0x47 &&
      buffer[4] === 0x0d &&
      buffer[5] === 0x0a &&
      buffer[6] === 0x1a &&
      buffer[7] === 0x0a;

    const isJpeg =
      buffer.length >= 3 &&
      buffer[0] === 0xff &&
      buffer[1] === 0xd8 &&
      buffer[2] === 0xff;

    if (!isPng && !isJpeg) {
      console.error('Error: file magic bytes do not match PNG or JPEG');
      process.exit(1);
    }

    const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
    fs.mkdirSync(outputDir, { recursive: true });

    const destPath = path.join(outputDir, 'entry.png');
    fs.writeFileSync(destPath, buffer);

    console.log(`Successfully wrote ${size} bytes to ${destPath}`);
  } catch (err) {
    console.error('Error in main:', err);
    process.exit(1);
  }
}

main();
