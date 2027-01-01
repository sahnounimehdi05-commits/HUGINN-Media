import { Link } from 'react-router';
import { PageHeader } from '../../ui/Layout';

export function NotFound() {
  return (
    <>
      <PageHeader title="Page introuvable" />
      <p className="text-ink-soft">Cette page n'existe pas (ou pas encore). <Link to="/" className="text-sage-deep underline underline-offset-4">Revenir à aujourd'hui</Link></p>
    </>
  );
}
