/**
 * Bouwt de sleutel voor de formulierlimiet uit álle adresgegevens van het verzoek samen.
 * Eén header die de afzender zelf kan invullen (zoals het eerste deel van x-forwarded-for)
 * mag nooit alleen de sleutel bepalen: dan kan iemand de limiet van een ander vol laten lopen.
 * De delen die de infrastructuur toevoegt, kan een afzender niet gelijk maken aan die van een ander.
 */
export function getRateLimitKey(headers: Headers): string {
  const part = (name: string) =>
    (headers.get(name) ?? "")
      .split(",")
      .map((v) => v.trim().toLowerCase())
      .filter(Boolean)
      .join(",")
      .slice(0, 400);
  const parts = [part("cf-connecting-ip"), part("x-real-ip"), part("x-forwarded-for")];
  return parts.some(Boolean) ? parts.join("|") : "unknown";
}
