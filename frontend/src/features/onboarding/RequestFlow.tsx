import {useState} from 'react'
import {Outlet} from 'react-router-dom'
type Details=Record<string,string>
export function RequestFlow(){
 const [details,setDetails]=useState<Details>()
 return <Outlet context={{details,setDetails}}/>
}
