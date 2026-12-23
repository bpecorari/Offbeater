import * as prettier from "prettier";
import fs from "fs";
const f=process.argv[2];let s=fs.readFileSync(f,"utf8");
const opt={printWidth:120,singleQuote:true,semi:true,trailingComma:"none",arrowParens:"avoid"};
// scripts
let out="",i=0;
for(const m of s.matchAll(/<script>([\s\S]*?)<\/script>/g)){out+=s.slice(i,m.index)+"<script>\n"+(await prettier.format(m[1],{...opt,parser:"babel"}))+"</script>";i=m.index+m[0].length}
out+=s.slice(i);s=out;out="";i=0;
for(const m of s.matchAll(/<style>([\s\S]*?)<\/style>/g)){out+=s.slice(i,m.index)+"<style>\n"+(await prettier.format(m[1],{parser:"css",printWidth:120}))+"</style>";i=m.index+m[0].length}
out+=s.slice(i);fs.writeFileSync(f,out);
