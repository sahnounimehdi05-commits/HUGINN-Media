import { useEffect, useState } from 'react';
import { useData } from '../../app/data';
import { useSettings } from '../../app/hooks';
import { updateSettings, type SettingsPatch } from '../../data/settings';
import { Field, Select, TextInput } from '../../ui/Field';
import { PageHeader, Section } from '../../ui/Layout';
import { AreasSection } from './AreasSection';
import { BackupSection } from './BackupSection';
import { DataCheckSection, StorageSection } from './StorageSection';

export function SettingsPage() {
  const { db } = useData();
  const settings = useSettings();
  const [name, setName] = useState('');
  useEffect(() => { if (settings) setName(settings.displayName); }, [settings?.displayName]); // eslint-disable-line react-hooks/exhaustive-deps
  if (!settings) return null;
  const save = (p: SettingsPatch) => updateSettings(db, p);

  return (
    <>
      <PageHeader title="Réglages">Tout est enregistré sur cet appareil, au fur et à mesure.</PageHeader>

      <Section title="Toi" id="profil">
        <div className="grid gap-6 md:grid-cols-2">
          <Field label="Prénom (facultatif)" hint="Utilisé seulement pour te saluer.">
            {(id, d) => <TextInput id={id} aria-describedby={d} value={name} maxLength={60} autoComplete="given-name"
              onChange={e => setName(e.target.value)} onBlur={() => name !== settings.displayName && save({ displayName: name.trim() })} />}
          </Field>
          <Field label="Thème">
            {id => (
              <Select id={id} value={settings.theme} onChange={e => save({ theme: e.target.value as 'system' | 'jour' | 'soir' })}>
                <option value="system">Comme l'appareil</option>
                <option value="jour">Jour (clair)</option>
                <option value="soir">Soir (sombre)</option>
              </Select>
            )}
          </Field>
          <Field label="La semaine commence le">
            {id => (
              <Select id={id} value={settings.weekStartsOn} onChange={e => save({ weekStartsOn: Number(e.target.value) as 1 | 7 })}>
                <option value={1}>Lundi</option>
                <option value={7}>Dimanche</option>
              </Select>
            )}
          </Field>
          <Field label="Ta journée commence à" hint="Avant cette heure, tu es encore « hier » : pratique si tu te couches tard.">
            {(id, d) => (
              <Select id={id} aria-describedby={d} value={settings.dayStartHour} onChange={e => save({ dayStartHour: Number(e.target.value) })}>
                {[0, 1, 2, 3, 4, 5, 6].map(h => <option key={h} value={h}>{h === 0 ? 'Minuit' : `${h} h`}</option>)}
              </Select>
            )}
          </Field>
          <Field label="Me rappeler de sauvegarder après" hint="Seulement s'il y a eu des modifications depuis.">
            {(id, d) => (
              <Select id={id} aria-describedby={d} value={settings.backupReminderDays} onChange={e => save({ backupReminderDays: Number(e.target.value) })}>
                {[1, 3, 7, 14, 30].map(n => <option key={n} value={n}>{n === 1 ? '1 jour' : `${n} jours`}</option>)}
              </Select>
            )}
          </Field>
        </div>
      </Section>

      <AreasSection />
      <BackupSection settings={settings} />
      <StorageSection />
      <DataCheckSection />
    </>
  );
}
