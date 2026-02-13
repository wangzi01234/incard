import './Input.css'

interface InputProps extends React.InputHTMLAttributes<HTMLInputElement | HTMLTextAreaElement> {
  label?: string
  error?: string
  multiline?: boolean
}

export default function Input({
  label,
  error,
  multiline = false,
  className = '',
  ...props
}: InputProps) {
  const InputComponent = multiline ? 'textarea' : 'input'

  return (
    <div className="input-wrapper">
      {label && <label className="input-label">{label}</label>}
      <InputComponent
        className={`input ${multiline ? 'textarea' : ''} ${error ? 'input-error' : ''} ${className}`}
        {...props}
      />
      {error && <span className="error-message">{error}</span>}
    </div>
  )
}
