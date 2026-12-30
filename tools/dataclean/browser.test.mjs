import {readFileSync} from "node:fs";
import vm from "node:vm";
import assert from "node:assert/strict";
import test from "node:test";
const paths=["tools/dataclean/browser-en.html","tools/dataclean/browser-ar.html"];
const pages=paths.map(p=>readFileSync(p,"utf8"));
const cores=pages.map(p=>p.split("/* DS9 CORE START */")[1].split("/* DS9 CORE END */")[0]);
test("same audited core in both languages, inline script compiles",()=>{
 assert.equal(cores[0],cores[1]);
 for(const p of pages){
  new vm.Script(p.split("<script>")[1].split("</script>")[0]);
  assert.ok(p.includes("connect-src 'none'"));
  assert.ok(!/<script\s+src=|<link\s+[^>]*href=/i.test(p));
 }
 assert.ok(pages[1].includes('lang="ar" dir="rtl"'));
});
const run=(expr)=>JSON.parse(vm.runInNewContext(cores[0]+"\nJSON.stringify("+expr+")"));
const audit=(s,d=",")=>run("auditCSV("+JSON.stringify(s)+","+JSON.stringify(d)+")");
test("demo reports expected findings",()=>{
 const r=run("demo()");
 assert.equal(r.status,"REVIEW");assert.equal(r.dataRecords,4);
 assert.equal(r.findings.duplicates,1);assert.equal(r.findings.ragged,1);
 assert.equal(r.findings.blankCells,1);assert.equal(r.findings.formulaCells,1);
});
test("normal CRLF and UTF-8 BOM",()=>assert.equal(audit("\uFEFFid,name\r\n1,عربي\r\n2,abc\r\n").status,"NO_FINDINGS"));
test("quoted delimiters, escaped quotes and multiline records",()=>{
 const r=audit('id,note\n1,"x, ""y""\nnext"\n1,"x, ""y""\nnext"');
 assert.equal(r.dataRecords,2);assert.equal(r.findings.duplicates,1);
});
test("alternate delimiter",()=>assert.equal(audit("id;name\n1;hello",";").status,"NO_FINDINGS"));
test("malformed quoting and invalid input reject",()=>{
 for(const s of ['a,b\n1,"abc','a\nx"y','a\n"x"z','a\nx\0y',''])assert.throws(()=>audit(s));
});
test("header and ragged formula findings",()=>{
 const r=audit(" Name ,name,,=X\n1,2,3,4,=Y");
 assert.equal(r.findings.duplicateHeaders,2);assert.equal(r.findings.blankHeaders,1);
 assert.equal(r.findings.formulaHeaders,1);assert.equal(r.findings.formulaCells,2);
 assert.equal(r.findings.ragged,1);
});
test("header only and blank record",()=>{
 assert.equal(audit("a,b\n").status,"NO_DATA");
 assert.equal(audit("a,b\n , \n").findings.blankRows,1);
});
test("limits and formula markers",()=>{
 assert.throws(()=>audit("x,".repeat(256)+"x"));
 assert.throws(()=>audit("a\n"+"x".repeat(65537)));
 assert.equal(audit("a\n -1\n@X\n\uFF1DX").findings.formulaCells,3);
});
test("report does not expose contents or header names",()=>{
 const r=JSON.stringify(audit("private_header\nsecret_value\n"));
 assert.ok(!r.includes("private_header"));assert.ok(!r.includes("secret_value"));
});