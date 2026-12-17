"""Fastest CSV Dedupe Sprint in Node.

Contract read from the kit rules before writing anything:
main.mjs reads /input/<id>.in, writes /output/<id>.out; the
header is printed once unchanged; exact duplicate DATA rows
are removed keeping the first occurrence in original order;
rows compare as whole lines; one trailing empty line is
ignored; every output line ends in a newline. The entry text
is the program itself, gate 1000 characters, judged on
correctness first, then speed and leanness, then clarity.

Edge cases handled on purpose: a data row identical to the
header still counts as data (the seen-set starts empty and
only data rows enter it); a file that is only a header, or
empty, still produces newline-terminated output; every .in
file in /input is processed, not just the first. One pass,
one Set, no per-row allocations beyond the split. Local
test: header + duplicated rows + a data row equal to the
header dedupes to header, first copies, header-as-data;
header-only and empty files produce correct output.
"""

import os

PROGRAM = """import{readdirSync,readFileSync,writeFileSync,mkdirSync}
  from'node:fs';
mkdirSync('/output',{recursive:true});
for(const f of readdirSync('/input')){
  if(!f.endsWith('.in'))continue;
  const lines=readFileSync('/input/'+f,'utf8').split('\\n');
  if(lines.at(-1)==='')lines.pop();
  const seen=new Set(),out=[];
  lines.forEach((line,i)=>{
    if(i===0)out.push(line);
    else if(!seen.has(line)){seen.add(line);out.push(line);}
  });
  writeFileSync('/output/'+f.slice(0,-3)+'.out',
    out.length?out.join('\\n')+'\\n':'');
}
"""


def check(program):
    assert 1 <= len(program) <= 1000, len(program)
    assert "seen.has(line)" in program
    return program


def emit(program):
    folder = "/output" if os.access("/", os.W_OK) else "./output"
    os.makedirs(folder, exist_ok=True)
    dest = os.path.join(folder, "entry.txt")
    with open(dest, "w", encoding="utf-8") as fh:
        fh.write(program)
    return dest


if __name__ == "__main__":
    text = check(PROGRAM)
    print(text)
    print(f"[{len(text)}/1000 chars -> {emit(text)}]")
