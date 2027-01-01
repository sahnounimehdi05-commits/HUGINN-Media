import { NavLink } from 'react-router';
import { MAIN_NAV, SYSTEM_NAV } from '../../app/nav';
import { PageHeader } from '../../ui/Layout';

/** « Plus » sur mobile : liste complète, modules à venir signalés comme tels et non cliquables. */
export function MorePage() {
  const items = [...MAIN_NAV.slice(1), ...SYSTEM_NAV];
  return (
    <>
      <PageHeader title="Plus" />
      <ul className="divide-y divide-line border-y border-line">
        {items.map(({ icon: Icon, ...i }) => (
          <li key={i.to}>
            {i.ready ? (
              <NavLink to={i.to} className="flex min-h-14 items-center gap-4 px-1 text-ink"><Icon size={20} strokeWidth={1.6} aria-hidden />{i.label}</NavLink>
            ) : (
              <span aria-disabled="true" className="flex min-h-14 items-center gap-4 px-1 text-ink-soft/70">
                <Icon size={20} strokeWidth={1.6} aria-hidden /><span className="flex-1">{i.label}</span>
                <span className="text-[12px] uppercase tracking-wider">étape {i.stage}</span>
              </span>
            )}
          </li>
        ))}
      </ul>
    </>
  );
}
