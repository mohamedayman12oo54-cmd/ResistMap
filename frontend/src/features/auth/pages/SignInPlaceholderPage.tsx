import { useNavigate } from 'react-router-dom';

export function SignInPlaceholderPage() {
  const navigate = useNavigate();
  return (
    <div className="flex min-h-screen flex-col items-center justify-center gap-6 bg-[#fdf3ee] p-8 text-center">
      <h1 className="text-3xl font-extrabold text-[#0d2b22]">Sign In</h1>
      <p className="max-w-md text-[15px] text-[#5b6e66]">
        Sign-in was not one of the supplied screens — this placeholder links back to the
        password recovery page that was implemented.
      </p>
      <button
        type="button"
        onClick={() => navigate('/forgot-password')}
        className="rounded-full bg-[#8e0e1f] px-6 py-3 text-[15px] font-semibold text-white"
      >
        Go to Forgot Password
      </button>
    </div>
  );
}
