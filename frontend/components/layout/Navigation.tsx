'use client';

import Link from 'next/link';
import { usePathname } from 'next/navigation';

interface NavItem {
  href: string;
  label: string;
}

const navItems: NavItem[] = [
  { href: '/dashboard', label: 'Dashboard' },
  { href: '/tasks', label: 'Tasks' },
];

interface NavigationProps {
  mobile?: boolean;
  onItemClick?: () => void;
}

export function Navigation({ mobile = false, onItemClick }: NavigationProps) {
  const pathname = usePathname();

  const baseStyles = mobile
    ? 'block px-3 py-2 rounded-md text-base font-medium'
    : 'px-3 py-2 rounded-md text-sm font-medium';

  const activeStyles = 'bg-primary-50 text-primary-700';
  const inactiveStyles = 'text-gray-600 hover:bg-gray-50 hover:text-gray-900';

  return (
    <nav className={mobile ? 'space-y-1' : 'flex space-x-4'}>
      {navItems.map((item) => {
        const isActive = pathname === item.href;

        return (
          <Link
            key={item.href}
            href={item.href}
            onClick={onItemClick}
            className={`${baseStyles} ${isActive ? activeStyles : inactiveStyles}`}
            aria-current={isActive ? 'page' : undefined}
          >
            {item.label}
          </Link>
        );
      })}
    </nav>
  );
}
