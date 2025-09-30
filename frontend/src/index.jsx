import React from "react";
import { createRoot } from "react-dom/client";

function App(){
  const [health, setHealth] = React.useState(null);

  React.useEffect(()=>{
    fetch("http://localhost:8000/health/").then(r=>r.json()).then(setHealth).catch(()=>setHealth({status:"offline"}))
  },[]);

  return (<div style={{fontFamily:'Arial, sans-serif',padding:20}}>
    <h1>PIM Platform - Platform (Completed)</h1>
    <p>Status backend: {health ? health.status : 'checking...'}</p>
    <p>Features included: Clinical studies CRUD (implementation), Audit log (hash chain), Basic auth implementation, Environmental KPIs (mock), ML demo</p>
  </div>)
}

createRoot(document.getElementById("root")).render(<App/>);
