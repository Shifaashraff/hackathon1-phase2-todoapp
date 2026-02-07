import { Metadata } from 'next';
import { Suspense } from 'react';
import { SigninForm } from '@/components/auth/SigninForm';
import { LoadingSpinner } from '@/components/ui/LoadingSpinner';

export const metadata: Metadata = {
  title: 'Sign In - Todo App',
  description: 'Sign in to your account to manage your tasks',
};

export default function SigninPage() {
  return (
    <div className="min-h-screen flex items-center justify-center px-4 py-12 sm:px-6 lg:px-8">
      <Suspense fallback={<LoadingSpinner size="lg" />}>
        <SigninForm />
      </Suspense>
    </div>
  );
}
