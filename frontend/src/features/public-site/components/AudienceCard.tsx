export default function AudienceCard({ image, title, text }: { image: string; title: string; text: string }) {
  return <article className="card person"><img src={image} alt="" loading="lazy" width={444} height={140} /><h3>{title}</h3><p>{text}</p></article>
}
