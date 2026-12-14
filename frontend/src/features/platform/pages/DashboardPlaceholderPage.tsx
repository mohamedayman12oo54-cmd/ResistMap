import { useNavigate } from 'react-router-dom';

export function DashboardPlaceholderPage() {
  const navigate = useNavigate();
  return (
    <div className="flex min-h-screen flex-col items-center justify-center gap-6 bg-[#fdf3ee] p-8 text-center">
      <h1 className="text-3xl font-extrabold text-[#0d2b22]">Dashboard</h1>
      <p className="max-w-md text-[15px] text-[#5b6e66]">
        This is a placeholder landing point — the onboarding tour and password recovery flow
        were the screens requested for pixel-exact implementation.
      </p>
      <button
        type="button"
        onClick={() => navigate('/onboarding/1')}
        className="rounded-full bg-[#8e0e1f] px-6 py-3 text-[15px] font-semibold text-white"
      >
        Replay onboarding tour
      </button>
    </div>
  );
}
