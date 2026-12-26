import { readFile } from "node:fs/promises";
import { relative, resolve } from "node:path";

const publicDirectory = resolve(__dirname, "../public");
const htmlCharacters: Record<string, string> = {
  "&": "&amp;",
  "<": "&lt;",
  ">": "&gt;",
  "\"": "&quot;",
  "'": "&#39;",
};

const escapeHtml = (value: string): string =>
  value.replace(/[&<>"']/g, (character) => htmlCharacters[character]);

export async function renderHtmlTemplate(
  fileName: string,
  values: Record<string, string | number>,
  htmlPlaceholders: string[] = [],
): Promise<string> {
  const templatePath = resolve(publicDirectory, fileName);
  const templateRelativePath = relative(publicDirectory, templatePath);
  if (templateRelativePath.startsWith("..")) {
    throw new Error(`View template is outside the public directory: ${fileName}`);
  }

  const template = await readFile(templatePath, "utf8");
  const rawPlaceholders = new Set(htmlPlaceholders);
  const rendered = template.replace(/\{\{([A-Z_]+)\}\}/g, (_match, key: string) => {
    const value = String(values[key] ?? "");
    return rawPlaceholders.has(key) ? value : escapeHtml(value);
  });
  const unresolvedPlaceholder = rendered.match(/\{\{[A-Z_]+\}\}/);
  if (unresolvedPlaceholder) {
    throw new Error(`Missing value for view placeholder ${unresolvedPlaceholder[0]} in ${fileName}`);
  }
  return rendered;
}
