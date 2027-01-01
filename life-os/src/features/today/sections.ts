import type { ComponentType } from 'react';
import { DeadlinesSection, GoalsSection, UpcomingSection } from './PlanSections';
/** Sections ajoutées à « Aujourd'hui » par les modules, dans cet ordre, après habitudes et tâches. */
export const TODAY_EXTRA_SECTIONS: ComponentType[] = [DeadlinesSection, UpcomingSection, GoalsSection];
