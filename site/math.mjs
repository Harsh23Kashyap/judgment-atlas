export const categories=['Inadequate','Adequate','Excessive','Unknown'];
export function summarize(matrix) {
  const reference=matrix.map(row=>row.reduce((a,b)=>a+b,0));
  const target=categories.map((_,j)=>matrix.reduce((n,row)=>n+row[j],0));
  const n=reference.reduce((a,b)=>a+b,0);
  let complete=0,delta=0;
  for(let i=0;i<3;i++)for(let j=0;j<3;j++){
    complete+=matrix[i][j];delta+=matrix[i][j]*((j===0?1:0)-(i===0?1:0));
  }
  return {n,reference,target,complete,completeMean:complete?delta/complete:null,
    lower:n?(target[0]-reference[0]-reference[3])/n:null,
    upper:n?(target[0]+target[3]-reference[0])/n:null};
}
export function endpoint(matrix,direction) {
  if(!['lower','upper'].includes(direction))throw new Error('Choose lower or upper');
  const completed=Array.from({length:3},()=>[0,0,0]);
  for(let i=0;i<4;i++)for(let j=0;j<4;j++){
    const a=i===3?(direction==='lower'?0:1):i;
    const b=j===3?(direction==='lower'?1:0):j;
    completed[a][b]+=matrix[i][j];
  }
  return completed;
}
export function cellBounds(cell) {
  return cell.total?{lower:cell.inadequate/cell.total,upper:(cell.inadequate+cell.unknown)/cell.total}:null;
}
