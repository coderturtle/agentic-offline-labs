export function add(a,b){ return a+b; }
export function titleCase(str){ return String(str).replace(/\w\S*/g,t=>t[0].toUpperCase()+t.slice(1).toLowerCase()); }