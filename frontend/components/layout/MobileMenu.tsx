'use client';

import { useState } from 'react';
import { useAuth } from '@/hooks/useAuth';
import { Navigation } from './Navigation';
import { Button } from '@/components/ui/Button';

interface MobileMenuProps {
  onSignOut: () => Promise<void>;
}

export function MobileMenu({ onSignOut }: MobileMenuProps) {
  const [isOpen, setIsOpen] = useState(false);
  const { user, isLoading } = useAuth();

  const toggleMenu = () => setIsOpen(!isOpen);
  const closeMenu = () => setIsOpen(false);

  const handleSignOut = async () => {
    closeMenu();
    await onSignOut();
  };

  return (
    <div className="relative">
      {/* Hamburger Button */}
      <button
        type="button"
        onClick={toggleMenu}
        className="inline-flex items-center justify-center p-2 rounded-md text-gray-600 hover:text-gray-900 hover:bg-gray-100 focus:outline-none focus:ring-2 focus:ring-inset focus:ring-primary-500 min-h-touch min-w-touch"
        aria-expanded={isOpen}
        aria-label="Toggle menu"
      >
        {isOpen ? (
          <svg
            className="h-6 w-6"
            fill="none"
            viewBox="0 0 24 24"
            stroke="currentColor"
          >
            <path
              strokeLinecap="round"
              strokeLinejoin="round"
              strokeWidth={2}
              d="M6 18L18 6M6 6l12 12"
            />
          </svg>
        ) : (
          <svg
            className="h-6 w-6"
            fill="none"
            viewBox="0 0 24 24"
            stroke="currentColor"
          >
            <path
              strokeLinecap="round"
              strokeLinejoin="round"
              strokeWidth={2}
              d="M4 6h16M4 12h16M4 18h16"
            />
          </svg>
        )}
      </button>

      {/* Mobile Menu Panel */}
      {isOpen && (
        <>
          {/* Backdrop */}
          <div
            className="fixed inset-0 z-40 bg-black bg-opacity-25"
            onClick={closeMenu}
            aria-hidden="true"
          />

          {/* Menu */}
          <div className="absolute right-0 top-full mt-2 w-64 z-50 bg-white rounded-lg shadow-lg border border-gray-200 py-2">
            {/* User Info */}
            {user && (
              <div className="px-4 py-3 border-b border-gray-200">
                <p className="text-sm font-medium text-gray-900">Signed in as</p>
                <p className="text-sm text-gray-600 truncate">{user.email}</p>
              </div>
            )}

            {/* Navigation */}
            <div className="px-2 py-2">
              <Navigation mobile onItemClick={closeMenu} />
            </div>

            {/* Sign Out */}
            <div className="px-4 py-2 border-t border-gray-200">
              <Button
                variant="outline"
                size="sm"
                className="w-full"
                onClick={handleSignOut}
                disabled={isLoading}
              >
                Sign out
              </Button>
            </div>
          </div>
        </>
      )}
    </div>
  );
}
