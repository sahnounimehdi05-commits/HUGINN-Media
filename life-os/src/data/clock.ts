/** Horloge injectable (tests) et identifiants. */
export interface Clock { now(): Date }
export const systemClock: Clock = { now: () => new Date() };
export const newId = (): string => crypto.randomUUID();
