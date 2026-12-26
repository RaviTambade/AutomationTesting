import { renderHtmlTemplate } from "./renderHtmlTemplate";

export const renderLoginPage = (error: string | null = null): Promise<string> =>
  renderHtmlTemplate("login.html", {
    ERROR_HIDDEN: error ? "" : "hidden",
    ERROR_MESSAGE: error ?? "",
  });
