// 앱 스크립트 압축: terser 5.51.4 기본 압축(compress)·이름 줄이기(mangle)
// 사용: node src/minify.js 입력.js 출력.js
const fs=require('fs'),path=require('path');
let T;try{T=require('terser');}catch(e){T=require(path.join(__dirname,'node_modules','terser'));}
(async()=>{
  const src=fs.readFileSync(process.argv[2],'utf8');
  const r=await T.minify(src,{compress:{},mangle:{}});
  if(r.error)throw r.error;
  fs.writeFileSync(process.argv[3],r.code);
  console.log('minified',src.length,'->',r.code.length,'terser',require(require.resolve('terser/package.json',{paths:[__dirname]})).version);
})().catch(e=>{console.error(e);process.exit(1);});
