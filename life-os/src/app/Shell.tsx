import { NavLink, Outlet } from 'react-router';
import { cx } from '../ui/cx';
import { MAIN_NAV, MOBILE_NAV, SYSTEM_NAV, type NavItem } from './nav';
import { Button } from '../ui/Button';
import { usePwa } from './pwa';
import { Plus } from 'lucide-react';
import { useQuickAdd } from './quickAdd';

function SideLink({ item }: { item: NavItem }) {
  const Icon = item.icon;
  if (!item.ready) {
    return (
      <span aria-disabled="true" title={`Arrive à l'étape ${item.stage}`} className="flex min-h-11 items-center gap-3 rounded-full px-4 text-ink-soft/70">
        <Icon size={19} strokeWidth={1.6} aria-hidden />
        <span className="flex-1">{item.label}</span>
        <span className="text-[11px] uppercase tracking-wider">à venir</span>
      </span>
    );
  }
  return (
    <NavLink to={item.to} end className={({ isActive }) => cx(
      'flex min-h-11 items-center gap-3 rounded-full px-4 transition-colors duration-150',
      isActive ? 'bg-sage-soft text-sage-deep font-medium' : 'text-ink hover:bg-sunken',
    )}>
      <Icon size={19} strokeWidth={1.6} aria-hidden />
      {item.label}
    </NavLink>
  );
}

function BottomLink({ item }: { item: NavItem }) {
  const Icon = item.icon;
  const inner = (active: boolean) => (
    <>
      <span className={cx('grid h-8 w-14 place-items-center rounded-full transition-colors', active && 'bg-sage-soft text-sage-deep')}><Icon size={21} strokeWidth={1.6} aria-hidden /></span>
      <span className="text-[12px] leading-none">{item.label}</span>
    </>
  );
  if (!item.ready) return <span aria-disabled="true" className="flex min-h-14 flex-1 flex-col items-center justify-center gap-1 text-ink-soft/55">{inner(false)}</span>;
  return (
    <NavLink to={item.to} end className={({ isActive }) => cx('flex min-h-14 flex-1 flex-col items-center justify-center gap-1', isActive ? 'text-sage-deep' : 'text-ink-soft')}>
      {({ isActive }) => inner(isActive)}
    </NavLink>
  );
}

export function Shell() {
  const pwa = usePwa();
  const quick = useQuickAdd();
  return (
    <div className="min-h-dvh md:flex">
      <a href="#contenu" className="sr-only focus:not-sr-only focus:fixed focus:left-4 focus:top-4 focus:z-50 focus:rounded-full focus:bg-surface focus:px-4 focus:py-2">Aller au contenu</a>
      <nav aria-label="Navigation principale" className="hidden md:sticky md:top-0 md:flex md:h-dvh md:w-64 md:shrink-0 md:flex-col md:gap-1 md:border-r md:border-line md:px-4 md:py-8">
        <p className="mb-6 px-4 font-serif text-[22px]">LIFE OS</p>
        <Button variant="primary" className="mb-4 justify-start" onClick={() => quick.open()} aria-keyshortcuts="n"><Plus size={18} aria-hidden />Ajouter</Button>
        {MAIN_NAV.map(i => <SideLink key={i.to} item={i} />)}
        <div className="mt-auto space-y-1">{SYSTEM_NAV.map(i => <SideLink key={i.to} item={i} />)}</div>
      </nav>
      <div className="min-w-0 flex-1">
        {pwa.needRefresh && (
          <div role="status" className="flex flex-wrap items-center justify-center gap-3 border-b border-line bg-surface px-4 py-2 text-sm">
            Une nouvelle version de LIFE OS est prête.
            <Button size="sm" variant="secondary" onClick={pwa.update}>Mettre à jour</Button>
          </div>
        )}
        <main id="contenu" className="mx-auto w-full max-w-[880px] px-5 pb-32 pt-[max(2.5rem,env(safe-area-inset-top))] md:px-10 md:pb-16 md:pt-14">
          <Outlet />
        </main>
      </div>
      <button type="button" aria-label="Ajouter" onClick={() => quick.open()}
        className="fixed right-5 z-30 grid size-14 cursor-pointer place-items-center rounded-full bg-sage text-on-sage shadow-float md:hidden"
        style={{ bottom: 'calc(4.5rem + env(safe-area-inset-bottom))' }}><Plus size={24} aria-hidden /></button>
      <nav aria-label="Navigation" className="fixed inset-x-0 bottom-0 z-30 flex border-t border-line bg-bg/95 pb-[env(safe-area-inset-bottom)] backdrop-blur md:hidden">
        {MOBILE_NAV.map(i => <BottomLink key={i.to} item={i} />)}
      </nav>
    </div>
  );
}
