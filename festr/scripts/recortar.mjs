// Tira o fundo a uma fotografia (objeto recortado sobre as cores do Festr). Corre localmente, sem servicos externos.
// Numa pasta temporaria: npm init -y && npm i @imgly/background-removal-node ; copiar este ficheiro para la e correr:
//   node recortar.mjs entrada.jpg saida.png
// Depois ver o resultado sobre a cor de fundo (partes claras do objeto podem perder-se), corrigir a mascara com PIL
// e gravar em festr/fotos/recortes/<nome>.webp
import {removeBackground} from '@imgly/background-removal-node';
import fs from 'fs';
const [,, i, o] = process.argv;
const r = await removeBackground(new Blob([fs.readFileSync(i)], {type: 'image/jpeg'}), {model: 'medium'});
fs.writeFileSync(o, Buffer.from(await r.arrayBuffer()));
