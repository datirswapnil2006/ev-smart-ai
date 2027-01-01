export default function SuggestionCard({ icon: Icon, title, description, prompt, onSelect }) {
  return (
    <button
      type="button"
      onClick={() => onSelect(prompt)}
      className="group flex items-start gap-3.5 rounded-xl border border-slate-200 bg-white p-4 text-start shadow-2xs hover:border-blue-300 hover:bg-blue-50/30 hover:shadow-sm focus:outline-none focus:ring-2 focus:ring-blue-100 transition-all"
    >
      <div className="flex h-9 w-9 shrink-0 items-center justify-center rounded-lg bg-blue-50 text-blue-600 group-hover:bg-blue-600 group-hover:text-white transition-colors">
        <Icon className="h-4 w-4" />
      </div>
      <div className="min-w-0 flex-1">
        <p className="text-sm font-semibold text-slate-900 group-hover:text-blue-700 transition-colors">
          {title}
        </p>
        <p className="mt-0.5 text-xs text-slate-500 line-clamp-2">{description}</p>
      </div>
    </button>
  );
}
