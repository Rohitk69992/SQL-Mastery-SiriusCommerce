import {readFileSync,writeFileSync} from 'node:fs';
import {createRequire} from 'node:module';
const require=createRequire(new URL('../runtime/package.json',import.meta.url));
const viz=await require('@viz-js/viz').instance();
writeFileSync('docs/commerce.svg',viz.renderString(readFileSync('docs/commerce.dot','utf8'),{format:'svg'}));
