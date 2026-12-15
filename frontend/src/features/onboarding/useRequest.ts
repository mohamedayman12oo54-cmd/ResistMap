import {useOutletContext} from 'react-router-dom'
type Details=Record<string,string>
export const useRequest=()=>useOutletContext<{details?:Details;setDetails:(d:Details)=>void}>()
