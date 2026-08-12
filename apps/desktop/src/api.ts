export type Opportunity={id:string;title:string;platform:string;velocity:number;fit:number;competition:number;rights:string;score:number};
const BASE=import.meta.env.VITE_API_URL ?? 'http://127.0.0.1:8765';
export async function getOpportunities():Promise<Opportunity[]>{
  try{const r=await fetch(`${BASE}/api/opportunities`);if(!r.ok)throw new Error();return r.json()}catch{return demoOpportunities}
}
export const demoOpportunities:Opportunity[]=[
 {id:'1',title:'AI agents are becoming personal operating systems',platform:'YouTube',velocity:92,fit:96,competition:48,rights:'REFERENCE_ONLY',score:88},
 {id:'2',title:'Humanoid robots enter commercial warehouses',platform:'TikTok',velocity:87,fit:89,competition:54,rights:'REFERENCE_ONLY',score:82},
 {id:'3',title:'The creator economy moves to owned communities',platform:'Instagram',velocity:73,fit:91,competition:35,rights:'COMMERCIAL_USE_ALLOWED',score:79}
];

