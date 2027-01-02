import { afterEach, beforeEach, describe, expect, it, vi } from "vitest";
import {
  diffAddress,
  diffButton,
  getChangedPages,
  getCurrentPR,
  getCurrentPort,
  initDevInfo,
  isChangedPage,
  isDevServer,
  liveLink,
  wantsDiffOnLoad,
} from "../dev-info";

const richDiff = vi.hoisted(() => ({ on: false }));

vi.mock("../rich-diff", () => ({
  toggleRichDiff: vi.fn(async () => {
    richDiff.on = !richDiff.on;
    return richDiff.on;
  }),
}));

describe("dev-info", () => {
  let originalLocation: Location;

  const live = vi.fn();

  beforeEach(() => {
    live.mockReset().mockResolvedValue({ status: 200 });
    vi.stubGlobal("fetch", live);
    originalLocation = window.location;
    (window as any).location = undefined;
  });

  afterEach(() => {
    window.location = originalLocation;
    vi.unstubAllGlobals();
    vi.restoreAllMocks();
  });

  describe("isDevServer", () => {
    it("should return true for localhost", () => {
      window.location = { hostname: "localhost" } as Location;
      expect(isDevServer()).toBe(true);
    });

    it("should return true for 127.0.0.1", () => {
      window.location = { hostname: "127.0.0.1" } as Location;
      expect(isDevServer()).toBe(true);
    });

    it("should return false for production domain", () => {
      window.location = { hostname: "idvork.in" } as Location;
      expect(isDevServer()).toBe(false);
    });
  });

  describe("getCurrentPort", () => {
    it("should return port when specified", () => {
      window.location = { port: "3000" } as Location;
      expect(getCurrentPort()).toBe("3000");
    });

    it("should return 80 when no port specified", () => {
      window.location = { port: "" } as Location;
      expect(getCurrentPort()).toBe("80");
    });

    it("should return 4000 for Jekyll default", () => {
      window.location = { port: "4000" } as Location;
      expect(getCurrentPort()).toBe("4000");
    });
  });

  describe("getCurrentPR", () => {
    it("should return PR number when global variable is set", () => {
      (window as any).__GIT_PR__ = 123;
      expect(getCurrentPR()).toBe(123);
    });

    it("should return null when PR is not set", () => {
      (window as any).__GIT_PR__ = null;
      expect(getCurrentPR()).toBe(null);
    });

    it("should return null when PR is not a number", () => {
      (window as any).__GIT_PR__ = "not-a-number";
      expect(getCurrentPR()).toBe(null);
    });
  });

  describe("getChangedPages", () => {
    it("returns the permalinks the build embedded", () => {
      (window as any).__GIT_CHANGED__ = ["/time-allocation", "/build-life-you-want"];
      expect(getChangedPages()).toEqual(["/time-allocation", "/build-life-you-want"]);
    });

    it("drops anything that is not a site path", () => {
      (window as any).__GIT_CHANGED__ = ["/ok", "https://evil.example", 7, null];
      expect(getChangedPages()).toEqual(["/ok"]);
    });

    it("is empty when the build embedded nothing", () => {
      (window as any).__GIT_CHANGED__ = null;
      expect(getChangedPages()).toEqual([]);
    });
  });

  describe("isChangedPage", () => {
    it("matches the current path against changed permalinks, ignoring trailing slashes", () => {
      expect(isChangedPage("/time-allocation", ["/ai-orchestrator", "/time-allocation"])).toBe(true);
      expect(isChangedPage("/time-allocation/", ["/time-allocation"])).toBe(true);
      expect(isChangedPage("/time", ["/time-allocation"])).toBe(false);
      expect(isChangedPage("/", [])).toBe(false);
    });
  });

  describe("banner", () => {
    const banner = () => document.getElementById("dev-info-banner") as HTMLElement;

    beforeEach(() => {
      window.location = { hostname: "localhost", port: "4001", pathname: "/foo" } as Location;
      (window as any).__GIT_BRANCH__ = "mimo-envs";
      (window as any).__GIT_PR__ = 933;
      (window as any).__GIT_CHANGED__ = ["/foo"];
      document.body.innerHTML = "";
      initDevInfo();
    });

    afterEach(() => {
      (window as any).__GIT_BRANCH__ = undefined;
      (window as any).__GIT_PR__ = undefined;
      (window as any).__GIT_CHANGED__ = undefined;
      document.body.innerHTML = "";
    });

    it("shows branch, PR and diff as icons plus values, without label words", () => {
      const text = banner().textContent?.replace(/\s+/g, " ").trim();
      expect(text).toBe("mimo-envs | #933 | Changed: /foo | | Live ↗");
    });

    it("takes its own room above the page, so it can't cover the menu", () => {
      document.body.innerHTML = "<nav></nav>";
      initDevInfo();
      expect(document.body.firstElementChild).toBe(banner());
      expect(banner().style.position).toBe("sticky");
      expect(document.body.style.paddingTop).toBe("");
    });

    it("folds a long list of changed pages behind its count", () => {
      const pages = Array.from({ length: 40 }, (_, i) => `/page-${i}`);
      (window as any).__GIT_CHANGED__ = pages;
      document.body.innerHTML = "";
      initDevInfo();
      const list = banner().querySelector("details") as HTMLDetailsElement;
      expect(list.open).toBe(false);
      expect(list.querySelector("summary")?.textContent?.trim()).toBe("Changed: 40 pages");
      expect([...list.querySelectorAll("a")].map((a) => a.getAttribute("href"))).toEqual(pages);
    });

    it("keeps a hover tooltip for every icon-only item", () => {
      expect(banner().querySelector('[title="Branch"] code')?.textContent).toBe("mimo-envs");
      expect(banner().querySelector('[title="Port"]')).toBeNull();
      expect(banner().querySelector("#dev-diff-toggle")?.getAttribute("title")).toBe("Diff vs main");
    });

    it("never puts a title on an icon, which the Font Awesome kit would render as visible text", () => {
      expect(banner().querySelectorAll("i[title]")).toHaveLength(0);
    });
  });

  describe("liveLink", () => {
    it("opens this page on the live site", async () => {
      const a = liveLink("/amazon-vs-agents");
      await new Promise((done) => setTimeout(done));
      expect(a.href).toBe("https://idvork.in/amazon-vs-agents");
      expect(a.textContent).toBe("Live ↗");
    });

    it("says when the page isn't there yet, and is no link then", async () => {
      live.mockResolvedValue({ status: 404 });
      const a = liveLink("/humans-vs-agents");
      await vi.waitFor(() => expect(a.textContent).toBe("Not live yet"));
      expect(a.hasAttribute("href")).toBe(false);
    });

    it("stays a link when the live site can't be asked", async () => {
      live.mockRejectedValue(new TypeError("offline"));
      const a = liveLink("/foo");
      await new Promise((done) => setTimeout(done));
      expect(a.hasAttribute("href")).toBe(true);
    });
  });

  describe("diffButton", () => {
    it("is icon-only and flips its tooltip and pressed state between diff and exit", async () => {
      window.location = { pathname: "/foo", search: "", hash: "" } as Location;
      vi.spyOn(window.history, "replaceState").mockImplementation(() => {});
      const btn = diffButton();
      expect(btn.textContent?.trim()).toBe("");
      expect(btn.getAttribute("aria-label")).toBe("Diff vs main");
      expect(btn.getAttribute("aria-pressed")).toBe("false");

      btn.click();
      await vi.waitFor(() => expect(btn.getAttribute("aria-pressed")).toBe("true"));
      expect(btn.title).toBe("Exit diff");
      expect(btn.getAttribute("aria-label")).toBe("Exit diff");

      btn.click();
      await vi.waitFor(() => expect(btn.getAttribute("aria-pressed")).toBe("false"));
      expect(btn.title).toBe("Diff vs main");
    });
  });

  describe("diff on load", () => {
    beforeEach(() => window.sessionStorage.clear());

    const toggle = () => document.getElementById("dev-diff-toggle") as HTMLButtonElement;

    const load = (loc: Partial<Location>) => {
      window.location = {
        hostname: "localhost",
        port: "4001",
        pathname: "/foo",
        search: "",
        hash: "",
        ...loc,
      } as Location;
      (window as any).__GIT_BRANCH__ = "mimo-envs";
      (window as any).__GIT_CHANGED__ = ["/foo"];
      richDiff.on = false;
      document.body.innerHTML = "";
      initDevInfo();
    };

    afterEach(() => {
      (window as any).__GIT_BRANCH__ = undefined;
      (window as any).__GIT_CHANGED__ = undefined;
      document.body.innerHTML = "";
    });

    it("reads ?diff=1 and #diff, nothing else", () => {
      expect(wantsDiffOnLoad({ search: "?diff=1", hash: "" })).toBe(true);
      expect(wantsDiffOnLoad({ search: "?x=2&diff=1", hash: "" })).toBe(true);
      expect(wantsDiffOnLoad({ search: "", hash: "#diff" })).toBe(true);
      expect(wantsDiffOnLoad({ search: "?diff=0", hash: "" })).toBe(false);
      expect(wantsDiffOnLoad({ search: "", hash: "#diffusion" })).toBe(false);
      expect(wantsDiffOnLoad({ search: "", hash: "" })).toBe(false);
    });

    it.each([{ search: "?diff=1" }, { hash: "#diff" }])(
      "%o opens the diff as if the button was clicked once",
      async (loc) => {
        load(loc);
        await vi.waitFor(() => expect(toggle().getAttribute("aria-pressed")).toBe("true"));
        expect(toggle().title).toBe("Exit diff");
        expect(richDiff.on).toBe(true);
      },
    );

    it("keeps the view in the address, so a refresh comes back to it", async () => {
      const address = vi.spyOn(window.history, "replaceState").mockImplementation(() => {});
      load({ search: "?annotate=1" });
      toggle().click();
      await vi.waitFor(() => expect(address).toHaveBeenLastCalledWith(null, "", "/foo?annotate=1&diff=1"));
      await vi.waitFor(() => expect(toggle().disabled).toBe(false));
      toggle().click();
      await vi.waitFor(() => expect(address).toHaveBeenLastCalledWith(null, "", "/foo?annotate=1"));
    });

    it("carries over to the next page of the preview, until it is turned off", async () => {
      vi.spyOn(window.history, "replaceState").mockImplementation(() => {});
      const ready = (on: boolean) =>
        vi.waitFor(() => {
          expect(toggle().disabled).toBe(false);
          expect(toggle().getAttribute("aria-pressed")).toBe(String(on));
        });
      const nextPage = () => {
        document.getElementById("dev-info-banner")?.remove();
        richDiff.on = false;
        load({});
      };
      load({});
      toggle().click();
      await ready(true);
      nextPage();
      await ready(true);
      toggle().click();
      await ready(false);
      nextPage();
      await new Promise((r) => setTimeout(r, 0));
      await ready(false);
    });

    it("changes only the diff part of the address", () => {
      const at = (search: string, hash: string) => ({ pathname: "/foo", search, hash });
      expect(diffAddress(at("", "#water"), true)).toBe("/foo?diff=1#water");
      expect(diffAddress(at("?diff=1", "#water"), false)).toBe("/foo#water");
      expect(diffAddress(at("", "#diff"), false)).toBe("/foo");
    });

    it("leaves the diff off without the param", async () => {
      load({});
      await new Promise((r) => setTimeout(r, 0));
      expect(toggle().getAttribute("aria-pressed")).toBe("false");
      expect(richDiff.on).toBe(false);
    });

    it("does nothing on production, where there is no banner", () => {
      load({ hostname: "idvork.in", port: "", search: "?diff=1" });
      expect(document.getElementById("dev-info-banner")).toBeNull();
      expect(richDiff.on).toBe(false);
    });
  });
});
