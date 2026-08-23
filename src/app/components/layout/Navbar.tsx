import Link from "next/link";

export default function Navbar() {
  return (
    <nav className="fixed left-0 right-0 top-0 z-[1000] shadow-[0_1px_0_rgba(0,0,0,0.09)]">
      {/* TOP ROW */}
      <div className="flex justify-between gap-6 px-[30px] py-[18px]">
        {/* LEFT */}
        <div className="flex items-center gap-6">

          {/* Our Hotels */}
          <div className="group relative">
            <button
              type="button"
              className="flex items-center gap-2 bg-transparent font-[var(--font-inter)] text-[12px] font-medium tracking-[0.12em] text-[#1c1c1a]"
            >
              OUR HOTELS

              <svg
                width="14"
                height="14"
                viewBox="0 0 24 24"
                fill="none"
                stroke="currentColor"
                strokeWidth="1.5"
                className="transition-transform duration-300 group-hover:rotate-180"
              >
                <polyline points="6 9 12 15 18 9" />
              </svg>
            </button>

            {/* Hotels Dropdown */}
            <div className="invisible absolute left-0 top-[calc(100%+18px)] w-[270px] translate-y-2 border border-black/10 bg-white p-[22px] opacity-0 shadow-[0_15px_40px_rgba(0,0,0,0.1)] transition-all duration-300 group-hover:visible group-hover:translate-y-0 group-hover:opacity-100">
              <div className="mb-2 font-[var(--font-inter)] text-[11px] font-semibold uppercase tracking-[0.14em] text-[#b5522b]">
                Our Collection
              </div>

              <HotelLink
                name="Revaas"
                href="/revaas"
              />

              <HotelLink
                name="Barliyas"
                href="/barliyas"
              />
            </div>
          </div>
        </div>

        {/* LOGO */}
        <Link
          href="/"
          className="flex flex-col items-center justify-center text-[#1c1c1a]"
        >
          <span className="font-[var(--font-cormorant)] text-[32px] font-medium leading-[0.9] tracking-[0.18em]">
            REVAAS
          </span>

          <span className="mt-[5px] font-[var(--font-inter)] text-[7px] font-medium tracking-[0.45em]">
            COLLECTION
          </span>
        </Link>

        {/* BOOK NOW */}
        <div className="flex justify-end">
          <Link
            href="/booking"
            className="flex h-10 min-w-[120px] items-center justify-center bg-[#b5522b] px-5 font-[var(--font-inter)] text-[11px] font-semibold tracking-[0.12em] text-white transition-colors duration-300 hover:bg-[#2c3e2d]"
          >
            BOOK NOW
          </Link>
        </div>
      </div>

      {/* DIVIDER */}
      <div className="h-px w-full bg-black/10" />

      {/* BOTTOM NAV */}
      <div className="flex h-12 items-center justify-center">
        <div className="flex items-center gap-[38px]">
          <NavLink
            text="OUR HOTELS"
            href="#hotels"
          />

          <NavLink
            text="OUR OFFERS"
            href="/offers"
          />

          <NavLink
            text="WEDDINGS & EVENTS"
            href="/events"
          />

          <NavLink
            text="ACTIVITIES & EXPERIENCES"
            href="/experiences"
          />

          {/* MORE */}
          <div className="group relative">
            <button
              type="button"
              aria-label="More"
              className="flex h-8 w-8 flex-col items-center justify-center gap-1"
            >
              <span className="block h-[1.5px] w-[18px] bg-[#1c1c1a]" />
              <span className="block h-[1.5px] w-[18px] bg-[#1c1c1a]" />
              <span className="block h-[1.5px] w-[18px] bg-[#1c1c1a]" />
            </button>
          </div>
        </div>
      </div>
    </nav>
  );
}

/* =========================================
   HOTEL LINK
========================================= */

function HotelLink({
  name,
  href,
}: {
  name: string;
  href: string;
}) {
  return (
    <Link
      href={href}
      className="block py-[6px] font-[var(--font-cormorant)] text-[19px] text-[#1c1c1a] transition-colors duration-200 hover:text-[#b5522b]"
    >
      {name}
    </Link>
  );
}

/* =========================================
   NAV LINK
========================================= */

function NavLink({
  text,
  href,
}: {
  text: string;
  href: string;
}) {
  return (
    <Link
      href={href}
      className="relative whitespace-nowrap font-[var(--font-inter)] text-[11px] font-medium tracking-[0.1em] text-[#1c1c1a] after:absolute after:-bottom-[6px] after:left-0 after:h-px after:w-0 after:bg-[#b5522b] after:transition-all after:duration-300 hover:after:w-full"
    >
      {text}
    </Link>
  );
}

/* =========================================
   MORE LINK
========================================= */

function MoreLink({
  text,
  href,
}: {
  text: string;
  href: string;
}) {
  return (
    <Link
      href={href}
      className="block px-1 py-[9px] font-[var(--font-cormorant)] text-[17px] text-[#1c1c1a] transition-colors duration-200 hover:text-[#b5522b]"
    >
      {text}
    </Link>
  );
}